import axios, { AxiosError, type AxiosInstance } from 'axios'
import type { ApiResponse } from '@/types'

const baseURL = import.meta.env.VITE_API_BASE_URL || '/api/v1'

const client: AxiosInstance = axios.create({
  baseURL,
  timeout: 120000,
  headers: {
    'Content-Type': 'application/json'
  }
})

client.interceptors.request.use(
  (config) => {
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

client.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error: AxiosError<ApiResponse<never>>) => {
    const errorMessage = error.response?.data?.message || error.message
    const errorCode = error.response?.data?.error?.code || 'NETWORK_ERROR'

    return Promise.reject({
      message: errorMessage,
      code: errorCode,
      originalError: error
    })
  }
)

export default client
