<script setup lang="ts">
import { ref } from 'vue'

const code = ref('')
const review = ref('')
const loading = ref(false)

const reviewCode = async () => {
  if (!code.value.trim()) return
  loading.value = true
  try {
    const res = await fetch('/api/review', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ code: code.value })
    })
    const data = await res.json()
    review.value = data.review
  } catch (err) {
    review.value = 'Error: ' + (err as Error).message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="container">
    <h1>Code Review Assistant</h1>
    <p>AI-powered code review using Vertex AI Codey</p>

    <div class="editor">
      <textarea
        v-model="code"
        placeholder="Paste your code here..."
        rows="15"
      ></textarea>
    </div>

    <button @click="reviewCode" :disabled="loading" class="review-btn">
      {{ loading ? 'Analyzing...' : 'Review Code' }}
    </button>

    <div v-if="review" class="review-result">
      <h3>Review:</h3>
      <pre>{{ review }}</pre>
    </div>
  </div>
</template>

<style>
.container { max-width: 900px; margin: 0 auto; padding: 2rem; }
h1 { color: #333; }
textarea { width: 100%; padding: 1rem; font-family: monospace; font-size: 14px; border: 1px solid #ddd; border-radius: 8px; resize: vertical; }
.review-btn { width: 100%; padding: 1rem; background: #4285f4; color: white; border: none; border-radius: 8px; font-size: 1rem; cursor: pointer; margin-top: 1rem; }
.review-btn:disabled { background: #ccc; }
.review-result { margin-top: 2rem; padding: 1rem; background: #f5f5f5; border-radius: 8px; }
pre { white-space: pre-wrap; }
</style>
