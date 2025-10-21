const searchBox = document.getElementById('searchBox')
const recipeContainer = document.getElementById('recipes')

searchBox.addEventListener('input', async () => {
  const query = searchBox.value.trim()
  if (!query) {
    recipeContainer.innerHTML = ''
    return
  }

  const res = await fetch(`/search?q=${query}`)
  const data = await res.json()

  if (data.length === 0) {
    recipeContainer.innerHTML = '<p>No recipes found 😞</p>'
    return
  }

  recipeContainer.innerHTML = data.map(r => `
    <div class="card">
      <h2>${r.name}</h2>
      <p><strong>Time:</strong> ${r.time}</p>
      <p>${r.desc}</p>
      <p><strong>Ingredients:</strong> ${r.ingredients.join(', ')}</p>
    </div>
  `).join('')
})
