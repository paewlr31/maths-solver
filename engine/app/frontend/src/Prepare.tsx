import { useState, useRef } from 'react'
import { Link } from 'react-router-dom'
import { uploadImages, UploadResult } from './api'

const MAX_FILES = 20

export default function Prepare() {
  const inputRef = useRef<HTMLInputElement>(null)
  const [selected, setSelected] = useState<File[]>([])
  const [namePrefix, setNamePrefix] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<UploadResult | null>(null)
  const [pasteToast, setPasteToast] = useState('')

  function handleFiles(files: FileList | null) {
    if (!files) return
    const arr = Array.from(files).slice(0, MAX_FILES)
    setSelected((prev) => [...prev, ...arr])
    setResult(null)
  }

  function handlePaste(e: React.ClipboardEvent) {
    const items = e.clipboardData.items
    const images: File[] = []
    for (let i = 0; i < items.length; i++) {
      if (items[i].type.startsWith('image/')) {
        const file = items[i].getAsFile()
        if (file) {
          images.push(new File([file], `clipboard-${Date.now()}-${i}.png`, { type: file.type }))
        }
      }
    }
    if (images.length === 0) return
    e.preventDefault()
    const toAdd = images.slice(0, MAX_FILES - selected.length)
    if (toAdd.length === 0) return
    setSelected((prev) => [...prev, ...toAdd])
    setResult(null)
    setPasteToast(`Wklejono ${toAdd.length} obrazk${toAdd.length === 1 ? '' : 'ów'}`)
    setTimeout(() => setPasteToast(''), 3000)
  }

  async function handleUpload() {
    if (selected.length === 0) return
    setLoading(true)
    setResult(null)
    try {
      const res = await uploadImages(selected, namePrefix.trim() || undefined)
      setResult(res)
      if (res.tasks.length > 0) setSelected([])
    } catch (e: any) {
      setResult({ tasks: [], failed: [{ image: '', error: e.message }] })
    } finally {
      setLoading(false)
    }
  }

  const totalSize = selected.reduce((s, f) => s + f.size, 0)

  return (
    <div onPaste={handlePaste}>
      <div className="mb-6">
        <h2 className="text-lg font-semibold text-gray-800 mb-1">Przygotuj zadania</h2>
        <p className="text-sm text-gray-500">
          Wybierz zdjęcia, przeciągnij je lub wklej zrzut ekranu (Ctrl+V).
          Każde zdjęcie zostanie przesłane do Gemini, a wynikowa treść trafi jako nowe zadanie do bazy.
        </p>
      </div>

      <div className="bg-white rounded-xl border border-gray-200 p-6 space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">Nazwa (opcjonalny prefiks)</label>
          <input
            value={namePrefix}
            onChange={(e) => setNamePrefix(e.target.value)}
            placeholder="np. matura_2026"
            className="w-full sm:w-80 px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400"
          />
        </div>

        <div
          className="border-2 border-dashed border-gray-300 rounded-xl p-8 text-center cursor-pointer hover:border-indigo-400 hover:bg-indigo-50/30 transition-colors relative"
          onClick={() => inputRef.current?.click()}
        >
          <input
            ref={inputRef}
            type="file"
            accept="image/*,.pdf"
            multiple
            className="hidden"
            onChange={(e) => handleFiles(e.target.files)}
          />
          <div className="text-3xl text-gray-300 mb-2">📷</div>
          <div className="text-sm text-gray-500">
            <span className="text-indigo-600 font-medium">Kliknij</span> aby wybrać, przeciągnij lub <span className="text-indigo-600 font-medium">Ctrl+V</span>
          </div>
          <div className="text-xs text-gray-400 mt-1">
            JPG, PNG, PDF, WEBP — max {MAX_FILES} plików, do 20MB każdy
          </div>

          {pasteToast && (
            <div className="absolute top-2 right-2 bg-indigo-600 text-white text-xs px-3 py-1.5 rounded-full shadow animate-pulse">
              {pasteToast}
            </div>
          )}
        </div>

        {selected.length > 0 && (
          <div className="bg-gray-50 rounded-lg p-3 space-y-1">
            <div className="text-xs text-gray-500 font-medium mb-1">
              Wybrano {selected.length} plików ({_fmtSize(totalSize)})
            </div>
            {selected.map((f, i) => (
              <div key={i} className="text-sm text-gray-700 flex items-center gap-2">
                <span className="text-gray-400">·</span>
                <span className="truncate">{f.name}</span>
                <span className="text-xs text-gray-400">({_fmtSize(f.size)})</span>
              </div>
            ))}
          </div>
        )}

        <div className="flex gap-3">
          <button
            onClick={handleUpload}
            disabled={selected.length === 0 || loading}
            className="px-5 py-2 bg-indigo-600 text-white text-sm font-medium rounded-lg hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? 'Ekstrakcja...' : 'Wyślij i ekstrahuj'}
          </button>
          {selected.length > 0 && (
            <button
              onClick={() => { setSelected([]); setResult(null) }}
              className="px-4 py-2 text-sm text-gray-600 hover:text-gray-800 transition-colors"
            >
              Wyczyść
            </button>
          )}
        </div>
      </div>

      {loading && (
        <div className="mt-6 bg-amber-50 border border-amber-200 rounded-xl p-4 flex items-center gap-3">
          <div className="w-5 h-5 border-2 border-amber-400 border-t-transparent rounded-full animate-spin" />
          <span className="text-sm text-amber-700">Przetwarzanie obrazków przez Gemini...</span>
        </div>
      )}

      {result && (
        <div className="mt-6 space-y-4">
          {result.tasks.length > 0 && (
            <div className="bg-emerald-50 border border-emerald-200 rounded-xl p-4">
              <h3 className="text-sm font-semibold text-emerald-700 mb-3">
                Utworzono zadania ({result.tasks.length})
              </h3>
              <div className="space-y-2">
                {result.tasks.map((t) => (
                  <Link
                    key={t.id}
                    to={`/tasks/${t.id}`}
                    className="block bg-white rounded-lg p-3 border border-emerald-100 hover:border-emerald-300 transition-colors"
                  >
                    <div className="text-xs text-gray-400 mb-0.5">{t.name}</div>
                    <div className="text-sm text-gray-700 truncate">{t.content_preview}</div>
                  </Link>
                ))}
              </div>
            </div>
          )}

          {result.failed.length > 0 && (
            <div className="bg-red-50 border border-red-200 rounded-xl p-4">
              <h3 className="text-sm font-semibold text-red-700 mb-3">
                Błędy ({result.failed.length})
              </h3>
              <div className="space-y-1">
                {result.failed.map((f, i) => (
                  <div key={i} className="text-sm text-red-600 flex gap-2">
                    <span className="font-medium">{f.image}:</span>
                    <span>{f.error}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  )
}

function _fmtSize(bytes: number): string {
  if (bytes < 1024) return `${bytes}B`
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(0)}KB`
  return `${(bytes / 1024 / 1024).toFixed(1)}MB`
}
