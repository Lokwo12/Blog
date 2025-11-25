// This file contains JavaScript for handling the search functionality.

document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.getElementById('search-input');
    const searchResultsContainer = document.getElementById('search-results');

    searchInput.addEventListener('input', function() {
        const query = searchInput.value.toLowerCase();
        searchResultsContainer.innerHTML = '';

        if (query.length > 0) {
            fetch(`/search/?q=${query}`)
                .then(response => response.json())
                .then(data => {
                    if (data.results.length > 0) {
                        data.results.forEach(post => {
                            const resultItem = document.createElement('div');
                            resultItem.classList.add('search-result-item');
                            resultItem.innerHTML = `<a href="/posts/${post.id}/">${post.title}</a>`;
                            searchResultsContainer.appendChild(resultItem);
                        });
                    } else {
                        searchResultsContainer.innerHTML = '<p>No results found.</p>';
                    }
                })
                .catch(error => {
                    console.error('Error fetching search results:', error);
                });
        }
    });
});