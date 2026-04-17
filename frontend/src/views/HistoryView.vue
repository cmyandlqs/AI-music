<template>
  <div class="history-view">
    <n-tabs type="line" animated>
      <n-tab-pane name="lyrics" tab="📝 歌词历史">
        <div class="history-grid">
          <LyricsHistoryCard
            v-for="item in lyricsStore.history"
            :key="item.id"
            :item="item"
            @click="handleLyricsClick(item)"
          />
          <div v-if="lyricsStore.history.length === 0" class="empty-state">
            <p>暂无歌词历史</p>
            <n-button type="primary" @click="$router.push('/lyrics')">
              去生成歌词
            </n-button>
          </div>
        </div>
      </n-tab-pane>

      <n-tab-pane name="music" tab="🎵 音乐历史">
        <div class="history-grid">
          <MusicHistoryCard
            v-for="item in musicStore.history"
            :key="item.id"
            :item="item"
            @click="handleMusicClick(item)"
          />
          <div v-if="musicStore.history.length === 0" class="empty-state">
            <p>暂无音乐历史</p>
            <n-button type="primary" @click="$router.push('/music')">
              去生成音乐
            </n-button>
          </div>
        </div>
      </n-tab-pane>
    </n-tabs>
  </div>
</template>

<script setup lang="ts">
import { NTabs, NTabPane, NButton } from 'naive-ui'
import LyricsHistoryCard from '@/components/lyrics/LyricsHistoryCard.vue'
import MusicHistoryCard from '@/components/music/MusicHistoryCard.vue'
import { useLyricsStore } from '@/stores/lyrics'
import { useMusicStore } from '@/stores/music'
import type { LyricsHistoryItem } from '@/types/lyrics'
import type { MusicHistoryItem } from '@/types/music'

const lyricsStore = useLyricsStore()
const musicStore = useMusicStore()

const handleLyricsClick = (item: LyricsHistoryItem) => {
  lyricsStore.setCurrentResult(item)
}

const handleMusicClick = (item: MusicHistoryItem) => {
  musicStore.currentResult = item
}
</script>

<style scoped>
.history-view {
  height: 100%;
}

.history-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
  padding: 16px 0;
}

.empty-state {
  grid-column: 1 / -1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px;
  color: var(--text-secondary);
  gap: 16px;
}

.empty-state p {
  margin: 0;
}
</style>
