import type { MusicModel } from '@/types/music'

export const MUSIC_MODELS: Array<{
  value: MusicModel
  label: string
  description: string
  isPaid: boolean
}> = [
  {
    value: 'music-2.6',
    label: 'music-2.6 (推荐)',
    description: '文本生成音乐，仅限付费用户，RPM 较高',
    isPaid: true
  },
  {
    value: 'music-2.6-free',
    label: 'music-2.6-free (限免版)',
    description: '所有用户可用，RPM 较低',
    isPaid: false
  },
  {
    value: 'music-cover',
    label: 'music-cover (翻唱)',
    description: '基于参考音频生成翻唱，仅限付费用户',
    isPaid: true
  },
  {
    value: 'music-cover-free',
    label: 'music-cover-free (翻唱限免版)',
    description: '基于参考音频生成翻唱，所有用户可用',
    isPaid: false
  }
]

export const SAMPLE_RATES = [
  { label: '16000 Hz', value: 16000 },
  { label: '24000 Hz', value: 24000 },
  { label: '32000 Hz', value: 32000 },
  { label: '44100 Hz', value: 44100 }
]

export const BITRATES = [
  { label: '32000 bps', value: 32000 },
  { label: '64000 bps', value: 64000 },
  { label: '128000 bps', value: 128000 },
  { label: '256000 bps', value: 256000 }
]

export const AUDIO_FORMATS = [
  { label: 'MP3', value: 'mp3' },
  { label: 'WAV', value: 'wav' },
  { label: 'PCM', value: 'pcm' }
]

export const OUTPUT_FORMATS = [
  { label: 'Hex (默认)', value: 'hex' },
  { label: 'URL (24小时有效)', value: 'url' }
]
