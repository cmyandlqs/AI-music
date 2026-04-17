import type { RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'home',
    redirect: '/lyrics'
  },
  {
    path: '/lyrics',
    name: 'lyrics',
    component: () => import('@/views/LyricsView.vue'),
    meta: {
      title: '歌词生成',
      icon: '🎵'
    }
  },
  {
    path: '/music',
    name: 'music',
    component: () => import('@/views/MusicView.vue'),
    meta: {
      title: '音乐生成',
      icon: '🎹'
    }
  },
  {
    path: '/history',
    name: 'history',
    component: () => import('@/views/HistoryView.vue'),
    meta: {
      title: '历史记录',
      icon: '📚'
    }
  },
  {
    path: '/settings',
    name: 'settings',
    component: () => import('@/views/SettingsView.vue'),
    meta: {
      title: '设置',
      icon: '⚙️'
    }
  }
]

export default routes
