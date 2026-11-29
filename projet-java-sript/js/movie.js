document.addEventListener('DOMContentLoaded', () => {
  const movieContainer = document.getElementById('movie-details-container');

  if (movieContainer) {
    async function initMovie() {
      const params = new URLSearchParams(window.location.search);
      const imdbID = params.get('imdbID');

      if (!imdbID) {
        showError(movieContainer, "Aucun identifiant de film fourni.");
        return;
      }

      showLoader(movieContainer);

      try {
        const movie = await getMovieById(imdbID);
        renderMovie(movie);
      } catch (error) {
        showError(movieContainer, "Impossible de charger les détails du film.");
      }
    }

    function renderMovie(movie) {
      const posterSrc = movie.Poster !== "N/A" ? movie.Poster : 'https://placehold.co/300x450?text=Pas+d+image';
      const dvdDate = movie.DVD && movie.DVD !== "N/A" ? formatDateFR(movie.DVD) : "Non disponible";
      
      const ratingsHtml = movie.Ratings && movie.Ratings.length > 0 
        ? `<div class="ratings">
            <h3>Notes :</h3>
            <ul>
              ${movie.Ratings.map(r => `<li><strong>${r.Source}:</strong> ${r.Value}</li>`).join('')}
            </ul>
           </div>`
        : '';

      movieContainer.innerHTML = `
        <article class="movie-detail">
          <div class="detail-poster">
            <img src="${posterSrc}" alt="Affiche de ${movie.Title}">
          </div>
          <div class="detail-content">
            <h1>${movie.Title} <span class="year">(${movie.Year})</span></h1>
            
            <div class="meta-tags">
              <span class="tag genre">${movie.Genre}</span>
              <span class="tag runtime">${movie.Runtime}</span>
              <span class="tag rated">${movie.Rated}</span>
            </div>

            <div class="plot">
              <h3>Synopsis</h3>
              <p>${movie.Plot}</p>
            </div>

            <div class="credits">
              <p><strong>Réalisateur :</strong> ${movie.Director}</p>
              <p><strong>Acteurs :</strong> ${movie.Actors}</p>
              <p><strong>Sortie DVD :</strong> ${dvdDate}</p>
            </div>

            ${ratingsHtml}

            <a href="javascript:history.back()" class="btn-secondary">← Retour</a>
          </div>
        </article>
      `;
    }

    initMovie();
  }
});
