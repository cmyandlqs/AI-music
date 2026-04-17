import { ref } from 'vue'
import { useMessage, useDialog, useNotification } from 'naive-ui'

const message = useMessage()
const notification = useDialog()

export function useToast() {
  const success = (message: string) => {
    message.success(message)
  }

  const error = (message: string) => {
    message.error(message)
  }

  const warning = (message: string) => {
    message.warning(message)
  }

  const info = (message: string) => {
    message.info(message)
  }

  return {
    success,
    error,
    warning,
    info
  }
}
