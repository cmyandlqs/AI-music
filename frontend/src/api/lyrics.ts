import client from './client'
import type { LyricsGenerateRequest, LyricsGenerateResponse } from '@/types/lyrics'

export const lyricsApi = {
  generate: async (request: LyricsGenerateRequest): Promise<LyricsGenerateResponse> => {
    const response = await client.post<LyricsGenerateResponse>('/lyrics/generate', request)
    return response.data as unknown as LyricsGenerateResponse
  }
}
