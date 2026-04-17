export interface HealthResponse {
  status: string
  version: string
  timestamp: string
}

export interface SelectOption {
  label: string
  value: string | number
}

export interface ModelInfo {
  value: MusicModel
  label: string
  description: string
  isPaid: boolean
}

export type MusicModel = 'music-2.6' | 'music-2.6-free' | 'music-cover' | 'music-cover-free'
