import client from './client'
import type { MusicGenerateRequest, MusicGenerateResponse } from '@/types/music'

export const musicApi = {
  generate: async (request: MusicGenerateRequest): Promise<MusicGenerateResponse> => {
    const response = await client.post<MusicGenerateResponse>('/music/generate', request)
    return response.data as unknown as MusicGenerateResponse
  },

  convertToMp3: async (hexData: string, filename = 'output.mp3'): Promise<Blob> => {
    const response = await client.post<Blob>(
      '/audio/convert/hex-to-mp3',
      { hex_data: hexData, filename },
      { responseType: 'blob' }
    )
    return response.data
  }
}
