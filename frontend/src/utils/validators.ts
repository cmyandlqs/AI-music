export const validatePrompt = (prompt: string): string | null => {
  if (prompt.length > 2000) {
    return '提示词不能超过 2000 字符'
  }
  return null
}

export const validateLyrics = (lyrics: string): string | null => {
  if (lyrics.length > 3500) {
    return '歌词不能超过 3500 字符'
  }
  return null
}

export const validateApiKey = (key: string): string | null => {
  if (!key.trim()) {
    return 'API Key 不能为空'
  }
  if (!key.startsWith('sk-')) {
    return 'API Key 格式不正确'
  }
  return null
}

export const validateAudioUrl = (url: string): string | null => {
  if (!url) return null
  try {
    new URL(url)
    return null
  } catch {
    return '音频 URL 格式不正确'
  }
}
