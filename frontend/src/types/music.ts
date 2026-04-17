export type MusicModel = 'music-2.6' | 'music-2.6-free' | 'music-cover' | 'music-cover-free'
export type OutputFormat = 'url' | 'hex'
export type AudioFormat = 'mp3' | 'wav' | 'pcm'

export type SampleRate = 16000 | 24000 | 32000 | 44100
export type Bitrate = 32000 | 64000 | 128000 | 256000

export interface AudioSetting {
  sample_rate?: SampleRate
  bitrate?: Bitrate
  format?: AudioFormat
}

export interface MusicGenerateRequest {
  model: MusicModel
  prompt?: string
  lyrics?: string
  audio_url?: string
  audio_base64?: string
  stream?: boolean
  output_format?: OutputFormat
  audio_setting?: AudioSetting
  aigc_watermark?: boolean
  lyrics_optimizer?: boolean
  is_instrumental?: boolean
}

export interface MusicExtraInfo {
  music_duration: number
  music_sample_rate: number
  music_channel: number
  bitrate: number
  music_size: number
}

export interface MusicGenerateResponse {
  status: number
  audio?: string
  extra_info?: MusicExtraInfo
}

export interface MusicHistoryItem extends MusicGenerateResponse {
  id: string
  model: MusicModel
  prompt?: string
  createdAt: string
}
