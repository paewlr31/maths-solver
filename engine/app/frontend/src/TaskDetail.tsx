import { memo, useState, useEffect, useRef } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { fetchTask, addFeedback, deleteFeedback, updateBlock, addInsertBlock, deleteInsertBlock, fixTask, publishTask, queueTask, reprocessTask, connectLogs, Block, InsertBlock } from './api'
import Markdown from './Markdown'
import GeometryBlock from './GeometryBlock'

function BlockIcon({ type }: { type: string }) {
  switch (type) {
    case 'heading': return <span className="text-gray-400 text-xs">¶</span>
    case 'text': return <span className="text-gray-400 text-xs">¶</span>
    case 'formula': return <span className="text-gray-400 text-xs">∑</span>
    case 'question': return <span className="text-amber-500 text-xs">?</span>
    case 'warning': return <span className="text-amber-500 text-xs">⚠</span>
    case 'list': return <span className="text-gray-400 text-xs">≡</span>
    case 'insight': return <span className="text-indigo-500 text-xs">💡</span>
    default: return <span className="text-gray-400 text-xs">•</span>
  }
}

interface DisplayEntry {
  isPlaceholder: boolean
  originalIndex: number
  block?: Block
  insertBlock?: InsertBlock
}

function computeDisplayBlocks(taskBlocks: Block[], solutionBlocks: Block[], insertBlocks: InsertBlock[] | null | undefined): DisplayEntry[] {
  const allBlocks = [...taskBlocks, ...solutionBlocks]
  const sorted = [...(insertBlocks || [])].sort((a, b) => a.insert_after - b.insert_after)
  const result: DisplayEntry[] = []
  let nextIns = 0
  for (let i = 0; i < allBlocks.length; i++) {
    result.push({ isPlaceholder: false, originalIndex: i, block: allBlocks[i] })
    while (nextIns < sorted.length && sorted[nextIns].insert_after === i) {
      result.push({ isPlaceholder: true, originalIndex: -1, insertBlock: sorted[nextIns] })
      nextIns++
    }
  }
  return result
}

export default function TaskDetail() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const taskId = id!
  const qc = useQueryClient()
  const [logs, setLogs] = useState<string[]>([])
  const logEnd = useRef<HTMLDivElement>(null)
  const [generalText, setGeneralText] = useState('')
  const [suggestedApproach, setSuggestedApproach] = useState('')

  const { data, isLoading, refetch } = useQuery({
    queryKey: ['task', taskId],
    queryFn: () => fetchTask(taskId),
  })

  useEffect(() => {
    if (data?.task.status !== 'running' && data?.task.status !== 'queued' && data?.task.status !== 'fixing') return
    setLogs([])
    const clean = connectLogs(taskId, (line) => {
      if (line === '__DONE__' || line === '__WS_ERROR__') { refetch(); return }
      setLogs((l) => [...l, line])
    })
    return clean
  }, [taskId, data?.task.status])

  useEffect(() => {
    logEnd.current?.scrollIntoView({ behavior: 'smooth' })
  }, [logs])

  const queueMut = useMutation({
    mutationFn: queueTask,
    onSuccess: () => { qc.invalidateQueries({ queryKey: ['task', taskId] }); setLogs([]) },
  })

  const fixMut = useMutation({
    mutationFn: fixTask,
    onSuccess: () => refetch(),
  })

  const publishMut = useMutation({
    mutationFn: publishTask,
    onSuccess: () => refetch(),
  })

  const reprocessMut = useMutation({
    mutationFn: (approach: string) => reprocessTask(taskId, approach),
    onSuccess: () => { setSuggestedApproach(''); refetch() },
  })

  const generalMut = useMutation({
    mutationFn: (text: string) => addFeedback(taskId, null, text),
    onSuccess: () => { setGeneralText(''); refetch() },
  })

  if (isLoading) return <div className="text-center py-12 text-gray-400">Ładowanie...</div>
  if (!data) return <div className="text-center py-12 text-gray-400">Nie znaleziono zadania</div>

  const { task, blocks, svgs } = data

  const blk = blocks as any
  const taskBlocks: Block[] = blk?.task || []
  const solutionBlocks: Block[] = blk?.solution || blk?.blocks || []

  const showLogs = ['running', 'queued', 'fixing'].includes(task.status)
  const showErrorLogs = ['failed'].includes(task.status)
  const generalFeedbacks = task.feedback?.filter((fb) => fb.krok === null || fb.krok === undefined) || []
  const displayEntries = computeDisplayBlocks(taskBlocks, solutionBlocks, task.insert_blocks)
  let lastRealIdx: number | null = null
  for (const entry of displayEntries) {
    if (!entry.isPlaceholder) lastRealIdx = entry.originalIndex
  }

  return (
    <div className="flex flex-col lg:flex-row gap-6">
      <div className="flex-1 min-w-0">
        <div className="bg-white border border-gray-200 rounded-xl p-5 mb-4">
          <div className="flex items-start justify-between gap-3 mb-3">
            <div>
              <h2 className="text-lg font-semibold text-gray-800">{task.name || 'Zadanie'}</h2>
              <span className={`inline-block text-xs font-medium mt-1 px-2 py-0.5 rounded-full ${STATUS_PILL[task.status] || 'bg-gray-100 text-gray-600'}`}>
                {task.status}
              </span>
            </div>
            <div className="flex gap-2 shrink-0">
              {(task.status === 'pending' || task.status === 'failed') && (
                <button onClick={() => queueMut.mutate(taskId)} disabled={queueMut.isPending}
                        className="px-3 py-1.5 bg-indigo-600 text-white text-sm font-medium rounded-lg hover:bg-indigo-700 disabled:opacity-50 transition-colors">
                  {queueMut.isPending ? '...' : task.status === 'failed' ? 'Spróbuj ponownie' : 'Uruchom'}
                </button>
              )}
            </div>
          </div>
          <div className="text-sm text-gray-700 bg-gray-50 rounded-lg p-4 font-sans leading-relaxed"><Markdown>{task.content.replace(/#vis-start[\s\S]*?#vis-end/g, '').trim()}</Markdown></div>

          {taskBlocks.length > 0 && (
            <div className="space-y-3 mt-4">
              {taskBlocks.map((b, idx) => (
                <BlockCard key={idx} block={b} blockIndex={idx} taskId={taskId} feedback={task.feedback} refetch={refetch} />
              ))}
            </div>
          )}

          {task.error_log && (
            <div className="mt-4 bg-red-50 border border-red-200 rounded-lg p-3 text-sm text-red-700">
              <strong className="block mb-1">Błąd:</strong>
              <pre className="whitespace-pre-wrap font-mono text-xs">{task.error_log}</pre>
            </div>
          )}

          {(task.status === 'running' || task.status === 'queued' || task.status === 'fixing') && (
            <div className="mt-4 flex items-center gap-2 text-amber-600 text-sm font-medium">
              <span className="inline-block w-2.5 h-2.5 bg-amber-400 rounded-full animate-pulse" />
              Pipeline w trakcie...
            </div>
          )}
        </div>

        {(solutionBlocks.length > 0 || (task.insert_blocks ?? []).length > 0) && (
          <div className="space-y-0 mb-4">
            <h3 className="text-sm font-semibold text-gray-600 uppercase tracking-wider mb-3">Rozwiązanie</h3>
            {(() => {
              let prevRealIdx: number | null = null
              return displayEntries.map((entry, i) => {
                const showSep = !entry.isPlaceholder && prevRealIdx !== null
                const insAfter = prevRealIdx
                if (!entry.isPlaceholder) prevRealIdx = entry.originalIndex
                return (
                  <div key={entry.isPlaceholder ? `ins-${entry.insertBlock!.id}` : `blk-${entry.originalIndex}`}>
                    {showSep && (
                      <BlockSeparator insertAfter={insAfter!} taskId={taskId} refetch={refetch} />
                    )}
                    {entry.isPlaceholder ? (
                      <PendingBlockCard insertBlock={entry.insertBlock!} taskId={taskId} refetch={refetch} />
                    ) : (
                      <BlockCard block={entry.block!} blockIndex={entry.originalIndex} taskId={taskId} feedback={task.feedback} refetch={refetch} />
                    )}
                  </div>
                )
              })
            })()}
            {lastRealIdx !== null && (
              <BlockSeparator insertAfter={lastRealIdx} taskId={taskId} refetch={refetch} />
            )}
          </div>
        )}

        {svgs && Object.keys(svgs).length > 0 && (
          <div className="mb-4">
            <h3 className="text-sm font-semibold text-gray-600 uppercase tracking-wider mb-2">Wizualizacje SVG</h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {Object.entries(svgs).map(([name, svg]) => (
                <div key={name} className="bg-white border border-gray-200 rounded-xl p-3"
                     dangerouslySetInnerHTML={{ __html: svg }} />
              ))}
            </div>
          </div>
        )}

        {task.status === 'reviewing' && (
          <div className="flex gap-3 mb-4">
            <button onClick={() => fixMut.mutate(taskId)} disabled={fixMut.isPending}
                    className="px-4 py-2 bg-amber-500 text-white text-sm font-medium rounded-lg hover:bg-amber-600 disabled:opacity-50 transition-colors">
              {fixMut.isPending ? 'Poprawianie...' : 'Popraw'}
            </button>
            <button onClick={() => publishMut.mutate(taskId)} disabled={publishMut.isPending}
                    className="px-4 py-2 bg-emerald-600 text-white text-sm font-medium rounded-lg hover:bg-emerald-700 disabled:opacity-50 transition-colors">
              {publishMut.isPending ? 'Publikowanie...' : 'Publikuj'}
            </button>
          </div>
        )}
      </div>

      <div className="lg:w-80 shrink-0 sticky top-20 self-start">
        {showLogs ? (
          <>
            <h3 className="text-sm font-semibold text-gray-600 uppercase tracking-wider mb-2">Logi pipeline'u</h3>
            <div className="bg-gray-900 text-gray-100 rounded-xl p-3 h-[500px] overflow-y-auto font-mono text-xs leading-relaxed">
              {logs.length === 0 && (
                <p className="text-gray-500 italic">Brak logów...</p>
              )}
              {logs.map((l, i) => <div key={i} className="whitespace-pre-wrap break-all">{l}</div>)}
              <div ref={logEnd} />
            </div>
          </>
        ) : showErrorLogs ? (
          <div className="bg-red-50 border border-red-200 rounded-xl p-3">
            <h3 className="text-sm font-semibold text-red-700 mb-2">Błąd pipeline'u</h3>
            <pre className="whitespace-pre-wrap font-mono text-xs text-red-600 leading-relaxed max-h-[400px] overflow-y-auto">{task.error_log || 'Brak szczegółów błędu'}</pre>
          </div>
        ) : (
          <>
            <h3 className="text-sm font-semibold text-gray-600 uppercase tracking-wider mb-2">Feedback ogólny</h3>
            <div className="bg-white border border-gray-200 rounded-xl p-3">
              <textarea value={generalText}
                        onChange={(e) => setGeneralText(e.target.value)}
                        placeholder="Ogólna uwaga do rozwiązania..."
                        rows={3}
                        className="w-full px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400" />
              <button onClick={() => generalMut.mutate(generalText)}
                      disabled={!generalText.trim()}
                      className="mt-2 w-full px-3 py-1.5 bg-indigo-600 text-white text-xs font-medium rounded-lg hover:bg-indigo-700 disabled:opacity-50 transition-colors">
                Wyślij
              </button>
              {generalFeedbacks.length > 0 && (
                <div className="mt-3 space-y-2 border-t border-gray-200 pt-3">
                  {task.feedback!
                    .map((fb, idx) => ({ fb, idx }))
                    .filter(({ fb }) => fb.krok === null || fb.krok === undefined)
                    .map(({ fb, idx }) => (
                      <div key={idx} className="bg-gray-50 rounded-lg p-2.5 text-sm text-gray-700 relative group">
                        <button onClick={() => deleteFeedback(taskId, idx).then(() => refetch())}
                                className="absolute top-1 right-1 w-4 h-4 flex items-center justify-center text-gray-300 hover:text-red-500 rounded transition-colors opacity-0 group-hover:opacity-100 text-xs">
                          ✕
                        </button>
                        {fb.tresc}
                      </div>
                    ))}
                </div>
              )}
            </div>

            {task.status === 'reviewing' && (
              <>
                <hr className="my-4 border-gray-200" />
                <h3 className="text-sm font-semibold text-gray-600 uppercase tracking-wider mb-2">Rozwiąż na nowo</h3>
                <div className="bg-white border border-gray-200 rounded-xl p-3">
                  <p className="text-xs text-gray-500 mb-2">
                    Jeśli obecne rozwiązanie wymaga całkowicie nowego podejścia, opisz sugestię.
                  </p>
                  <textarea value={suggestedApproach}
                            onChange={(e) => setSuggestedApproach(e.target.value)}
                            placeholder="Np. rozwiąż z użyciem twierdzenia Talesa..."
                            rows={3}
                            className="w-full px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-amber-400" />
                  <button onClick={() => reprocessMut.mutate(suggestedApproach)}
                          disabled={reprocessMut.isPending}
                          className="mt-2 w-full px-3 py-1.5 bg-amber-500 text-white text-xs font-medium rounded-lg hover:bg-amber-600 disabled:opacity-50 transition-colors">
                    {reprocessMut.isPending ? 'Przetwarzanie...' : 'Rozwiąż na nowo'}
                  </button>
                </div>
              </>
            )}
          </>
        )}
      </div>
    </div>
  )
}

const STATUS_PILL: Record<string, string> = {
  pending: 'bg-gray-100 text-gray-600',
  queued: 'bg-amber-100 text-amber-700',
  running: 'bg-amber-100 text-amber-700',
  fixing: 'bg-amber-100 text-amber-700',
  reviewing: 'bg-blue-100 text-blue-700',
  published: 'bg-emerald-100 text-emerald-700',
  failed: 'bg-red-100 text-red-700',
}

const RenderBlock = memo(function RenderBlock({ block }: { block: Block }) {
  switch (block.type) {
    case 'heading':
      return <div className="font-semibold text-gray-800"><Markdown>{block.content}</Markdown></div>
    case 'text':
      return <div className="text-sm text-gray-700 leading-relaxed"><Markdown>{block.content}</Markdown></div>
    case 'formula':
      return <div className="py-2"><Markdown>{block.content}</Markdown></div>
    case 'question':
      return (
        <div>
          <div className="text-sm text-indigo-700 font-medium mb-1"><Markdown>{block.content}</Markdown></div>
          {block.answer && (
            <details className="text-sm text-gray-600 mt-1">
              <summary className="cursor-pointer text-indigo-500 hover:text-indigo-700 text-xs font-medium tracking-wide">
                Pokaż odpowiedź
              </summary>
              <div className="mt-2 pl-3 border-l-2 border-indigo-200"><Markdown>{block.answer}</Markdown></div>
            </details>
          )}
        </div>
      )
    case 'warning':
      return (
        <div className="text-sm text-amber-800 bg-amber-50 border border-amber-200 rounded-lg p-3">
          <Markdown>{block.content}</Markdown>
        </div>
      )
    case 'list':
      return <div className="text-sm text-gray-700"><Markdown>{block.content}</Markdown></div>
    case 'insight':
      return (
        <div className="text-sm text-indigo-800 bg-indigo-50 border border-indigo-200 rounded-lg p-3">
          <Markdown>{block.content}</Markdown>
        </div>
      )
    case 'geometry':
      return <GeometryBlock block={block} />
    default:
      return <div className="text-sm text-gray-700"><Markdown>{block.content}</Markdown></div>
  }
})

function getBlockCode(block: Block): string {
  return block.type === 'geometry' && block.js ? block.js : block.content
}

const BlockCard = memo(function BlockCard({
  block,
  blockIndex,
  taskId,
  feedback,
  refetch,
}: {
  block: Block
  blockIndex: number
  taskId: string
  feedback: { krok: number | null; tresc: string }[] | null | undefined
  refetch: () => void
}) {
  const [expanded, setExpanded] = useState(false)
  const [text, setText] = useState('')
  const [editing, setEditing] = useState(false)
  const [editContent, setEditContent] = useState(getBlockCode(block))

  const feedbackMut = useMutation({
    mutationFn: () => addFeedback(taskId, blockIndex, text),
    onSuccess: () => { setText(''); refetch() },
  })

  const deleteMut = useMutation({
    mutationFn: (index: number) => deleteFeedback(taskId, index),
    onSuccess: () => refetch(),
  })

  const deleteCellMut = useMutation({
    mutationFn: () => addFeedback(taskId, blockIndex, 'usuń komórkę'),
    onSuccess: () => refetch(),
  })

  const saveEditMut = useMutation({
    mutationFn: () => updateBlock(taskId, blockIndex, editContent, block.type === 'geometry' ? 'js' : 'content'),
    onSuccess: () => { setEditing(false); refetch() },
  })

  const slotComments = feedback?.filter((fb) => fb.krok === blockIndex) || []
  const hasIssue = feedback?.some((fb) => fb.krok === blockIndex) || false

  return (
    <div className={`bg-white border rounded-xl transition-colors cursor-pointer ${hasIssue ? 'border-amber-300 opacity-50' : 'border-gray-200 hover:border-gray-300'}`}>
      <div onClick={() => !editing && setExpanded(!expanded)} className="p-4">
        <div className="text-xs text-gray-400 mb-1 font-mono flex items-center gap-1.5">
          <BlockIcon type={block.type} />
          <span>{block.type}</span>
          <span>&middot;</span>
          <span>#{blockIndex + 1}</span>
        </div>

        {editing ? (
          <div onClick={(e) => e.stopPropagation()}>
            <textarea value={editContent}
                      onChange={(e) => setEditContent(e.target.value)}
                      rows={4}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400 font-sans" />
            <div className="flex gap-2 mt-2">
              <button onClick={() => saveEditMut.mutate()}
                      disabled={saveEditMut.isPending}
                      className="px-3 py-1 bg-emerald-600 text-white text-xs font-medium rounded-lg hover:bg-emerald-700 transition-colors">
                {saveEditMut.isPending ? '...' : 'Zapisz'}
              </button>
              <button onClick={() => { setEditing(false); setEditContent(getBlockCode(block)) }}
                       className="px-3 py-1 bg-gray-200 text-gray-700 text-xs font-medium rounded-lg hover:bg-gray-300 transition-colors">
                Anuluj
              </button>
            </div>
          </div>
        ) : (
          <RenderBlock block={block} />
        )}

        {slotComments.length > 0 && (
          <div className="mt-3 space-y-2">
            {feedback!
              .map((fb, idx) => ({ fb, idx }))
              .filter(({ fb }) => fb.krok === blockIndex)
              .map(({ fb, idx }) => (
                <div key={idx} className="bg-gray-50 border border-gray-200 rounded-lg p-3 relative">
                  <button onClick={(e) => { e.stopPropagation(); deleteMut.mutate(idx) }}
                          disabled={deleteMut.isPending}
                          className="absolute top-1.5 right-1.5 w-5 h-5 flex items-center justify-center text-gray-300 hover:text-red-500 hover:bg-red-50 rounded transition-colors text-xs leading-none">
                    ✕
                  </button>
                  <div className="text-sm text-gray-700 whitespace-pre-wrap">{fb.tresc}</div>
                </div>
              ))}
          </div>
        )}
      </div>

      <div className={`transition-all duration-500 overflow-hidden ${expanded ? 'max-h-24' : 'max-h-0'}`}>
        <div className="px-4 pb-4">
          <div className="flex items-end gap-2">
            <textarea value={text}
                      onChange={(e) => setText(e.target.value)}
                      placeholder="Treść komentarza..."
                      rows={2}
                      onClick={(e) => e.stopPropagation()}
                      className="flex-1 px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400" />
            <div className="flex flex-col gap-1 shrink-0">
              <button onClick={(e) => { e.stopPropagation(); feedbackMut.mutate() }}
                      disabled={!text.trim()}
                      className="px-3 py-1.5 bg-indigo-600 text-white text-xs font-medium rounded-lg hover:bg-indigo-700 disabled:opacity-50 transition-colors whitespace-nowrap">
                Dodaj komentarz
              </button>
              <div className="flex gap-1">
                <button onClick={(e) => { e.stopPropagation(); setEditing(true); setEditContent(getBlockCode(block)) }}
                        className="px-2 py-1 bg-gray-100 text-gray-600 text-xs rounded hover:bg-gray-200 transition-colors">
                  Zmień treść
                </button>
                <button onClick={(e) => { e.stopPropagation(); deleteCellMut.mutate() }}
                        disabled={deleteCellMut.isPending}
                        className="px-2 py-1 bg-red-50 text-red-600 text-xs rounded hover:bg-red-100 transition-colors">
                  Usuń
                </button>
              </div>
            </div>
          </div>
          <div className="flex justify-center mt-2">
            <button onClick={() => setExpanded(false)}
                    className="text-gray-400 hover:text-gray-600 text-xs transition-colors">
              ↑ zwiń
            </button>
          </div>
        </div>
      </div>
    </div>
  )
})

const PendingBlockCard = memo(function PendingBlockCard({
  insertBlock,
  taskId,
  refetch,
}: {
  insertBlock: InsertBlock
  taskId: string
  refetch: () => void
}) {
  const cancelMut = useMutation({
    mutationFn: () => deleteInsertBlock(taskId, insertBlock.id),
    onSuccess: () => refetch(),
  })

  return (
    <div className="bg-white border-2 border-dashed border-indigo-300 rounded-xl p-4 opacity-80">
      <div className="text-xs text-indigo-500 font-medium mb-1 flex items-center gap-1.5">
        <span className="inline-block w-2 h-2 bg-indigo-400 rounded-full animate-pulse" />
        <span>Do dodania</span>
      </div>
      <div className="text-sm text-gray-600 italic mb-2">
        {insertBlock.description}
      </div>
      <button onClick={() => cancelMut.mutate()}
              disabled={cancelMut.isPending}
              className="px-2 py-1 bg-gray-100 text-gray-500 text-xs rounded hover:bg-red-50 hover:text-red-600 transition-colors">
        {cancelMut.isPending ? '...' : 'Anuluj'}
      </button>
    </div>
  )
})

function BlockSeparator({ insertAfter, taskId, refetch }: { insertAfter: number; taskId: string; refetch: () => void }) {
  const [adding, setAdding] = useState(false)
  const [addDesc, setAddDesc] = useState('')

  const addBlockMut = useMutation({
    mutationFn: () => addInsertBlock(taskId, insertAfter, addDesc),
    onSuccess: () => { setAdding(false); setAddDesc(''); refetch() },
  })

  if (adding) {
    return (
      <div className="py-2">
        <textarea value={addDesc}
                  onChange={(e) => setAddDesc(e.target.value)}
                  placeholder="Opisz czego brakuje..."
                  rows={2}
                  className="w-full px-3 py-2 border border-indigo-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400" />
        <div className="flex gap-2 mt-2">
          <button onClick={() => addBlockMut.mutate()}
                  disabled={addBlockMut.isPending || !addDesc.trim()}
                  className="px-3 py-1 bg-indigo-600 text-white text-xs font-medium rounded-lg hover:bg-indigo-700 disabled:opacity-50 transition-colors">
            {addBlockMut.isPending ? '...' : 'Dodaj'}
          </button>
          <button onClick={() => { setAdding(false); setAddDesc('') }}
                  className="px-3 py-1 bg-gray-200 text-gray-700 text-xs font-medium rounded-lg hover:bg-gray-300 transition-colors">
            Anuluj
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="group h-6 flex items-center justify-center -my-1.5 relative z-10 cursor-pointer"
         onClick={() => setAdding(true)}>
      <div className="w-full h-px bg-gray-200 group-hover:bg-indigo-300 transition-colors" />
      <div className="absolute flex items-center justify-center w-6 h-6 rounded-full bg-white border border-gray-300 group-hover:border-indigo-400 group-hover:bg-indigo-50 text-gray-400 group-hover:text-indigo-500 text-sm font-medium transition-colors opacity-0 group-hover:opacity-100">
        +
      </div>
    </div>
  )
}
