export interface ApiResponse<T> {
  success: boolean
  data: T | null
  message: string
  error: ApiError | null
}

export interface ApiError {
  code: string
  details?: Record<string, string>
}

export interface ApiErrorResponse {
  message: string
  code: string
  originalError: unknown
}
