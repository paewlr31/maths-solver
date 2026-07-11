const BASE = '/api'

export interface Task {
  id: string
  name?: string | null
  content: string
  status: string
  result_id?: string | null
  feedback?: { krok: number | null; tresc: string }[] | null
  insert_blocks?: InsertBlock[] | null
  error_log?: string | null
  created_at?: string
  updated_at?: string
}

export interface Block {
  type: string
  content: string
  answer?: string
  description?: string
  board?: { boundingbox: number[]; axis: boolean; grid?: boolean }
  elements?: { type: string; id?: string; coord?: number[]; label?: string; vertices?: string[]; center?: string; radius?: number; text?: string; style?: Record<string, any> }[]
  js?: string
}

export interface TaskSplit {
  task: Block[]
  solution: Block[]
}

export interface InsertBlock {
  id: string
  insert_after: number
  description: string
  created_at: string
}

export interface TaskDetail {
  task: Task
  blocks?: TaskSplit | { blocks: Block[] } | null
  svgs?: Record<string, string>
}

export async function fetchTasks(status?: string): Promise<Task[]> {
  const q = status ? `?status=${status}` : ''
  const r = await fetch(`${BASE}/tasks${q}`)
  return r.json()
}

export async function fetchTask(id: string): Promise<TaskDetail> {
  const r = await fetch(`${BASE}/tasks/${id}`)
  if (!r.ok) throw new Error('Not found')
  return r.json()
}

export async function createTask(content: string, name?: string): Promise<Task> {
  let url = `${BASE}/tasks?content=${encodeURIComponent(content)}`
  if (name) url += `&name=${encodeURIComponent(name)}`
  const r = await fetch(url, { method: 'POST' })
  return r.json()
}

export async function queueTask(id: string): Promise<any> {
  const r = await fetch(`${BASE}/tasks/${id}/queue`, { method: 'POST' })
  return r.json()
}

export async function addFeedback(id: string, krok: number | null, tresc: string): Promise<any> {
  const r = await fetch(`${BASE}/tasks/${id}/feedback`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ krok, tresc }),
  })
  return r.json()
}

export async function deleteFeedback(id: string, index: number): Promise<any> {
  const r = await fetch(`${BASE}/tasks/${id}/feedback`, {
    method: 'DELETE',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ index }),
  })
  return r.json()
}

export async function updateBlock(id: string, blockIndex: number, value: string, field: string = 'content'): Promise<Block> {
  const r = await fetch(`${BASE}/tasks/${id}/block/${blockIndex}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ [field]: value }),
  })
  return r.json()
}

export async function addInsertBlock(id: string, insertAfter: number, description: string): Promise<InsertBlock> {
  const r = await fetch(`${BASE}/tasks/${id}/insert-block`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ insert_after: insertAfter, description }),
  })
  return r.json()
}

export async function deleteInsertBlock(id: string, blockId: string): Promise<any> {
  const r = await fetch(`${BASE}/tasks/${id}/insert-block`, {
    method: 'DELETE',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ id: blockId }),
  })
  return r.json()
}

export async function fixTask(id: string): Promise<any> {
  const r = await fetch(`${BASE}/tasks/${id}/fix`, { method: 'POST' })
  return r.json()
}

export async function publishTask(id: string): Promise<any> {
  const r = await fetch(`${BASE}/tasks/${id}/publish`, { method: 'POST' })
  return r.json()
}

export async function reprocessTask(id: string, suggestedApproach: string): Promise<any> {
  const r = await fetch(`${BASE}/tasks/${id}/reprocess`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ suggested_approach: suggestedApproach }),
  })
  return r.json()
}

export interface UploadResult {
  tasks: { id: string; name: string | null; content_preview: string; status: string }[]
  failed: { image: string; error: string }[]
}

export async function uploadImages(files: File[], namePrefix?: string): Promise<UploadResult> {
  const form = new FormData()
  for (const f of files) form.append('images', f)
  if (namePrefix) form.append('name_prefix', namePrefix)
  const r = await fetch(`${BASE}/prepare/upload`, { method: 'POST', body: form })
  if (!r.ok) throw new Error(await r.text())
  return r.json()
}

export function connectLogs(id: string, onLog: (line: string) => void): () => void {
  const ws = new WebSocket(`ws://${location.host}/ws/tasks/${id}`)
  ws.onmessage = (e) => onLog(e.data)
  ws.onerror = () => onLog('__WS_ERROR__')
  return () => ws.close()
}
