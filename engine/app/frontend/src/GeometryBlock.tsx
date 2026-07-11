import { useEffect, useRef, useState } from 'react'
import type { Block } from './api'

declare global { interface Window { JXG: any } }

let geoCounter = 0

export default function GeometryBlock({ block }: { block: Block }) {
  const containerRef = useRef<HTMLDivElement>(null)
  const boardRef = useRef<any>(null)
  const idRef = useRef(`geo-${++geoCounter}`)
  const [showDetails, setShowDetails] = useState(false)

  useEffect(() => {
    if (!containerRef.current || !block.js) return
    const id = idRef.current

    containerRef.current.innerHTML = `<div id="${id}" class="w-full h-[400px]"></div>`

    try {
      if (!window.JXG) {
        containerRef.current.innerHTML = '<div class="text-sm text-gray-400 italic p-4">JSXGraph ładuje...</div>'
        return
      }
      if (!window.JXG.Options.text.useKatex) {
        window.JXG.Options.text.useKatex = true
      }
      const processedJs = block.js
        .replace(/'jxgbox\d*'/g, `'${id}'`)
        .replace(/"jxgbox\d*"/g, `"${id}"`)
        .replace(/^\s*\(function\s*(?:\([^)]*\))?\s*\{/, '')
        .replace(/\}\s*\)\s*\(\s*\)\s*;\s*$/, '')
      const boardVarMatch = processedJs.match(/(?:const|let|var)\s+(\w+)\s*=\s*JXG\.JSXGraph\.initBoard\b/)
      const boardVar = boardVarMatch ? boardVarMatch[1] : 'board'
      const fn = new Function('boardId', processedJs + `\nreturn ${boardVar};`)
      const board = fn(id)
      boardRef.current = board
    } catch (e) {
      console.error('GeometryBlock error:', e)
      containerRef.current.innerHTML = '<div class="text-sm text-red-400 italic p-4">Błąd wizualizacji</div>'
    }

    return () => {
      if (boardRef.current && window.JXG) {
        try { window.JXG.JSXGraph.freeBoard(boardRef.current) } catch (_) {}
        boardRef.current = null
      }
    }
  }, [block.js])

  if (!block.js) {
    return (
      <div className="bg-white border border-gray-200 rounded-xl p-4">
        <div className="text-sm text-gray-400 italic">Generowanie wizualizacji...</div>
      </div>
    )
  }

  const hasDetails = block.description || block.js

  return (
    <div className="w-full rounded-xl border border-gray-200 bg-white overflow-hidden">
      <div ref={containerRef} className="w-full" />

      {hasDetails && (
        <div className="border-t border-gray-100">
          <button
            onClick={() => setShowDetails((v) => !v)}
            className="w-full flex items-center justify-between px-4 py-2 text-xs text-gray-500 hover:text-gray-700 hover:bg-gray-50 transition-colors"
          >
            <span className="font-medium uppercase tracking-wider">
              {block.description ? 'Opis i kod' : 'Kod JS'}
            </span>
            <svg
              className={`w-4 h-4 transition-transform duration-200 ${showDetails ? 'rotate-180' : ''}`}
              fill="none" stroke="currentColor" viewBox="0 0 24 24"
            >
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
            </svg>
          </button>

          <div className={`transition-all duration-300 ease-in-out overflow-hidden ${showDetails ? 'max-h-[9999px]' : 'max-h-0'}`}>
            <div className="px-4 pb-3 space-y-2">
              {block.description && (
                <div>
                  <div className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1">Opis</div>
                  <div className="text-sm text-gray-700 leading-relaxed whitespace-pre-wrap">{block.description}</div>
                </div>
              )}
              {block.js && (
                <div>
                  <div className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1">Kod JS</div>
                  <pre className="text-xs text-gray-600 bg-gray-50 rounded-lg p-3 overflow-x-auto font-mono leading-relaxed whitespace-pre-wrap">{block.js}</pre>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
