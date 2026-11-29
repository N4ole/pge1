document.addEventListener('DOMContentLoaded', () => {
  const trendingGrid = document.getElementById('trending-grid');
  
  if (trendingGrid) {
    const recentGrid = document.getElementById('recent-grid');
    const loadMoreBtn = document.getElementById('load-more-btn');
    let recentPage = 1;


    const TRENDING_IDS = ['tt15398776', 'tt1517268', 'tt1630029'];

    async function loadTrending() {
      showLoader(trendingGrid);
      try {
        const promises = TRENDING_IDS.map(id => getMovieById(id));
        const movies = await Promise.all(promises);
        
        trendingGrid.innerHTML = '';
        movies.forEach(movie => {
          trendingGrid.appendChild(createMovieCard(movie));
        });
      } catch (error) {
        showError(trendingGrid, "Impossible de charger les tendances.");
      }
    }

    async function loadRecentMovies() {
      if (recentPage === 1) showLoader(recentGrid);
      
      try {
        const data = await searchMovies('movie', recentPage, '2024');
        
        if (recentPage === 1) recentGrid.innerHTML = '';
        
        if (data.Search) {
          data.Search.forEach(movie => {
            recentGrid.appendChild(createMovieCard(movie));
          });
          recentPage++;
        } else {
          if (recentPage === 1) showError(recentGrid, "Aucun film trouvé pour 2024.");
          loadMoreBtn.style.display = 'none';
        }
      } catch (error) {
        if (recentPage === 1) showError(recentGrid, error.message);
      }
    }


    loadTrending();
    loadRecentMovies();
    loadMoreBtn.addEventListener('click', loadRecentMovies);
  }
});
