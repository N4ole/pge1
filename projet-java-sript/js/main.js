// ==========================================
//  config de l'api
// ==========================================

const OMDB_API_KEY = "VOTRE_CLE_OMDB";
const API_URL = "https://www.omdbapi.com/";


function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}


function formatDateFR(dateString) {
  if (!dateString || dateString === "N/A") return "Date inconnue";
  const date = new Date(dateString);
  if (isNaN(date.getTime())) return dateString;
  return new Intl.DateTimeFormat('fr-FR').format(date);
}


class ApiError extends Error {
  constructor(message) {
    super(message);
    this.name = "ApiError";
  }
}

async function searchMovies(query, page = 1, year = null) {
  

  const url = new URL(API_URL);
  url.searchParams.append('apikey', OMDB_API_KEY);
  url.searchParams.append('s', query);
  url.searchParams.append('page', page);
  if (year) url.searchParams.append('y', year);

  try {
    const response = await fetch(url);
    if (!response.ok) throw new Error(`Erreur HTTP: ${response.status}`);
    
    const data = await response.json();
    if (data.Response === "False") {
      throw new ApiError(data.Error);
    }
    return data;
  } catch (error) {
    throw error;
  }
}

async function getMovieById(imdbID) {
  const url = new URL(API_URL);
  url.searchParams.append('apikey', OMDB_API_KEY);
  url.searchParams.append('i', imdbID);
  url.searchParams.append('plot', 'full');

  try {
    const response = await fetch(url);
    const data = await response.json();
    if (data.Response === "False") throw new ApiError(data.Error);
    return data;
  } catch (error) {
    throw error;
  }
}

// ==========================================
// affichage
// ==========================================

function createMovieCard(movie) {
  const article = document.createElement('article');
  article.className = 'movie-card';

  const posterSrc = movie.Poster !== "N/A" ? movie.Poster : 'https://placehold.co/300x450?text=Pas+d+image';

  article.innerHTML = `
    <div class="card-image">
      <img src="${posterSrc}" alt="Affiche de ${movie.Title}" loading="lazy">
    </div>
    <div class="card-content">
      <h3>${movie.Title}</h3>
      <p class="year">${movie.Year}</p>
      <a href="movie.html?imdbID=${movie.imdbID}" class="btn-details">En savoir plus</a>
    </div>
  `;

  return article;
}

function showLoader(element) {
  element.innerHTML = '<div class="loader">Chargement...</div>';
}

function showError(element, message) {
  element.innerHTML = `<div class="error">⚠️ ${message}</div>`;
}
