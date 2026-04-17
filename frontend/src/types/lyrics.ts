export type LyricsMode = 'write_full_song' | 'edit'

export interface LyricsGenerateRequest {
  mode: LyricsMode
  prompt?: string
  lyrics?: string
  title?: string
}

export interface LyricsGenerateResponse {
  song_title: string
  style_tags: string
  lyrics: string
}

export interface LyricsHistoryItem extends LyricsGenerateResponse {
  id: string
  createdAt: string
}
