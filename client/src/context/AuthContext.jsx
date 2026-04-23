import { useState, createContext } from 'react'
import api from '../services/api'

const AuthContext = createContext(null)

const AuthProvider = ({ childern }) => {
  const [user, setUser] = useState(null)
  // const login = (email, password) => {

  // }
  return (
    <AuthContext.Provider value={{ user, setUser, login }}>
      {childern}
    </AuthContext.Provider>
  )
}

export { AuthContext, AuthProvider }
