import type { Sentiment } from '../types'

const positiveWords = ['win', 'great', 'excited', 'happy', 'value', 'success']
const negativeWords = ['concern', 'risk', 'delay', 'blocker', 'issue', 'problem']

export const detectSentiment = (text: string): { sentiment: Sentiment; score: number } => {
  const lower = text.toLowerCase()
  const positivity =
    positiveWords.reduce(
      (score, word) => (lower.includes(word) ? score + 1 : score),
      0,
    ) || 0
  const negativity =
    negativeWords.reduce(
      (score, word) => (lower.includes(word) ? score + 1 : score),
      0,
    ) || 0
  const score = positivity - negativity

  if (score >= 2) return { sentiment: 'Positive', score: 0.8 }
  if (score <= -1) return { sentiment: 'Negative', score: -0.4 }
  return { sentiment: 'Neutral', score: 0.2 }
}
