import { BrowserRouter, Routes, Route } from 'react-router'
import Login from '../pages/auth/Login'
const AppRoutes = () => {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/">
          <Route index={true} element={<Login />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default AppRoutes
