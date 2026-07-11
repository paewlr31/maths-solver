import { Link, Route, Routes } from 'react-router-dom'
import Kanban from './Kanban'
import TaskDetail from './TaskDetail'
import Prepare from './Prepare'

export default function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      <header className="border-b bg-white shadow-sm sticky top-0 z-10">
        <div className="mx-auto max-w-7xl px-4 py-3 flex items-center justify-between">
          <div className="flex items-center gap-6">
            <h1 className="text-xl font-bold text-gray-800">Math Tutor</h1>
            <nav className="flex gap-4 text-sm">
              <Link to="/" className="text-indigo-600 hover:text-indigo-800 font-medium">
                Dashboard
              </Link>
              <Link to="/prepare" className="text-gray-500 hover:text-indigo-600 font-medium transition-colors">
                Przygotuj
              </Link>
            </nav>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-7xl px-4 py-6">
        <Routes>
          <Route path="/" element={<Kanban />} />
          <Route path="/tasks/:id" element={<TaskDetail />} />
          <Route path="/prepare" element={<Prepare />} />
        </Routes>
      </main>
    </div>
  )
}
