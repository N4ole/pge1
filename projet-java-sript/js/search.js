document.addEventListener('DOMContentLoaded', () => {
  const searchInput = document.getElementById('search-input');

  if (searchInput) {
    const resultsGrid = document.getElementById('search-results');
    const loadMoreBtn = document.getElementById('load-more-results');
    const resultsInfo = document.getElementById('results-info');
    
    let currentPage = 1;
    let currentQuery = '';

    async function performSearch(query, isNewSearch = true) {
      if (!query || query.length < 3) {
        resultsGrid.innerHTML = '';
        resultsInfo.textContent = '';
        loadMoreBtn.style.display = 'none';
        return;
      }

      if (isNewSearch) {
        currentPage = 1;
        currentQuery = query;
        showLoader(resultsGrid);
        loadMoreBtn.style.display = 'none';
      }

      try {
        const data = await searchMovies(currentQuery, currentPage);
        
        if (isNewSearch) {
          resultsGrid.innerHTML = '';
          resultsInfo.textContent = `${data.totalResults} résultats trouvés`;
        }

        if (data.Search) {
          data.Search.forEach(movie => {
            resultsGrid.appendChild(createMovieCard(movie));
          });

          const totalResults = parseInt(data.totalResults);
          const displayedResults = currentPage * 10;
          
          if (displayedResults < totalResults) {
            loadMoreBtn.style.display = 'block';
          } else {
            loadMoreBtn.style.display = 'none';
          }
        }
      } catch (error) {
        if (isNewSearch) {
          if (error.name === 'ApiError' && error.message === 'Movie not found!') {
            showError(resultsGrid, "Aucun film trouvé.");
            resultsInfo.textContent = '';
          } else {
            showError(resultsGrid, error.message);
          }
        }
        loadMoreBtn.style.display = 'none';
      }
    }

    const debouncedSearch = debounce((e) => {
      performSearch(e.target.value.trim());
    }, 500);

    searchInput.addEventListener('input', debouncedSearch);
    loadMoreBtn.addEventListener('click', () => {
      currentPage++;
      performSearch(currentQuery, false);
    });
  }
});
