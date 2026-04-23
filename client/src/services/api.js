import axios from "axios"
import axois from "axios"

const api = axios.create({
  baseURL : "http://localhost:8080/api",
  withCredentials: true, // for cookies if needed
})

export default api