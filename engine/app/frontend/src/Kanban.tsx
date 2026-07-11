import { useState, useEffect, useRef } from 'react'
import { Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { fetchTasks, createTask, queueTask, connectLogs, Task } from './api'

const COLUMNS = [
  { key: 'pending', label: 'Oczekujące' },
  { key: 'running', label: 'W trakcie' },
  { key: 'fixing', label: 'Poprawiane' },
  { key: 'reviewing', label: 'Do recenzji' },
  { key: 'published', label: 'Opublikowane' },
]

const STATUS_BG: Record<string, string> = {
  pending: 'bg-gray-100',
  running: 'bg-amber-50',
  queued: 'bg-amber-50',
  fixing: 'bg-amber-50',
  reviewing: 'bg-blue-50',
  published: 'bg-emerald-50',
  failed: 'bg-red-50',
}

const STATUS_BORDER: Record<string, string> = {
  pending: 'border-gray-200',
  running: 'border-amber-200',
  queued: 'border-amber-200',
  fixing: 'border-amber-200',
  reviewing: 'border-blue-200',
  published: 'border-emerald-200',
  failed: 'border-red-200',
}

export default function Kanban() {
  const qc = useQueryClient()
  const [newName, setNewName] = useState('')
  const [newContent, setNewContent] = useState('')
  const [logs, setLogs] = useState<Record<string, string[]>>({})
  const wsCleanups = useRef<Record<string, () => void>>({})

  const { data: tasks = [], isLoading } = useQuery({
    queryKey: ['tasks'],
    queryFn: () => fetchTasks(),
  })

  useEffect(() => {
    return () => {
      Object.values(wsCleanups.current).forEach((fn) => fn())
    }
  }, [])

  const createMut = useMutation({
    mutationFn: ({ content, name }: { content: string; name?: string }) => createTask(content, name),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ['tasks'] }); setNewContent(''); setNewName('') },
  })

  const queueMut = useMutation({
    mutationFn: queueTask,
    onSuccess: (_, id) => {
      qc.invalidateQueries({ queryKey: ['tasks'] })
      const clean = wsCleanups.current[id]
      if (clean) clean()
      setLogs((l) => ({ ...l, [id]: [] }))
      wsCleanups.current[id] = connectLogs(id, (line) => {
        if (line === '__DONE__' || line === '__WS_ERROR__') {
          qc.invalidateQueries({ queryKey: ['tasks'] })
          return
        }
        setLogs((l) => ({ ...l, [id]: [...(l[id] || []), line] }))
      })
    },
  })

  const grouped = Object.fromEntries(COLUMNS.map((c) => [c.key, [] as Task[]]))
  const failed: Task[] = []
  for (const t of tasks) {
    if (t.status === 'failed') failed.push(t)
    else if (grouped[t.status]) grouped[t.status].push(t)
    else grouped.pending.push(t)
  }

  return (
    <div>
      <form
        onSubmit={(e) => { e.preventDefault(); if (newContent.trim()) createMut.mutate({ content: newContent.trim(), name: newName.trim() || undefined }) }}
        className="flex gap-3 mb-6"
      >
        <input
          value={newName}
          onChange={(e) => setNewName(e.target.value)}
          placeholder="Nazwa (np. matura_2026_zad_2)"
          className="flex-1 sm:flex-none sm:w-56 px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400"
        />
        <input
          value={newContent}
          onChange={(e) => setNewContent(e.target.value)}
          placeholder="Treść zadania..."
          className="flex-1 px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400"
        />
        <button
          type="submit"
          disabled={createMut.isPending}
          className="px-4 py-2 bg-indigo-600 text-white text-sm font-medium rounded-lg hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        >
          {createMut.isPending ? 'Dodawanie...' : 'Dodaj'}
        </button>
      </form>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {COLUMNS.map((col) => {
          const items = grouped[col.key]
          const count = items?.length || 0
          return (
            <div key={col.key} className={`${STATUS_BG[col.key]} rounded-xl border ${STATUS_BORDER[col.key]} p-4`}>
              <h3 className="text-xs font-semibold uppercase tracking-wider text-gray-500 mb-3">
                {col.label} ({count})
              </h3>
              <div className="flex flex-col gap-2">
                {items?.map((t) => (
                  <Card key={t.id} task={t} logs={logs[t.id] || []}
                        onRun={() => queueMut.mutate(t.id)} />
                ))}
                {!items?.length && (
                  <p className="text-xs text-gray-400 italic">Brak zadań</p>
                )}
              </div>
            </div>
          )
        })}
      </div>

      {failed.length > 0 && (
        <div className="mt-6 bg-red-50 border border-red-200 rounded-xl p-4">
          <h3 className="text-xs font-semibold uppercase tracking-wider text-red-600 mb-3">
            Błędy ({failed.length})
          </h3>
          <div className="flex flex-col gap-2">
            {failed.map((t) => (
              <Card key={t.id} task={t} logs={[]}
                    onRun={() => queueMut.mutate(t.id)} />
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

function Card({ task, logs, onRun }: { task: Task; logs: string[]; onRun: () => void }) {
  const canQueue = task.status === 'pending' || task.status === 'failed'
  return (
    <Link to={`/tasks/${task.id}`}
      className="block bg-white rounded-lg p-3 border border-gray-100 hover:border-gray-300 hover:shadow-sm transition-all"
    >
      {task.name && (
        <div className="text-xs text-gray-400 mb-0.5 truncate">{task.name}</div>
      )}
      <div className="text-sm font-medium text-gray-800 mb-1 truncate">
        {task.content}
      </div>
      {logs.length > 0 && (
        <div className="text-xs text-gray-500 max-h-12 overflow-y-auto mb-1.5 font-mono leading-tight bg-gray-50 rounded p-1">
          {logs.slice(-3).map((l, i) => <div key={i}>{l}</div>)}
        </div>
      )}
      <div className="flex items-center gap-2 mt-1">
        {canQueue && (
          <button
            onClick={(e) => { e.stopPropagation(); onRun() }}
            className="text-xs px-2.5 py-1 bg-indigo-50 text-indigo-700 rounded-md hover:bg-indigo-100 font-medium transition-colors"
          >
            Uruchom
          </button>
        )}
        {task.status === 'running' && (
          <span className="text-xs text-amber-600 font-medium flex items-center gap-1">
            <span className="inline-block w-2 h-2 bg-amber-400 rounded-full animate-pulse" />
            W trakcie
          </span>
        )}
        {task.status === 'fixing' && (
          <span className="text-xs text-amber-600 font-medium flex items-center gap-1">
            <span className="inline-block w-2 h-2 bg-amber-400 rounded-full animate-pulse" />
            Poprawiane
          </span>
        )}
        {task.status === 'queued' && (
          <span className="text-xs text-amber-600 font-medium flex items-center gap-1">
            <span className="inline-block w-2 h-2 bg-amber-400 rounded-full animate-pulse" />
            W kolejce
          </span>
        )}
      </div>
    </Link>
  )
}
