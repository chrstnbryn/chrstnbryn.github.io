const searchInput = document.querySelector('#archive-search');
const archiveCards = [...document.querySelectorAll('.archive-card')];
const archiveCount = document.querySelector('#archive-count');
const archiveEmpty = document.querySelector('#archive-empty');

if (searchInput && archiveCount && archiveEmpty) {
  searchInput.addEventListener('input', () => {
    const query = searchInput.value.trim().toLocaleLowerCase();
    let visible = 0;

    for (const card of archiveCards) {
      const matches = card.textContent.toLocaleLowerCase().includes(query);
      card.hidden = !matches;
      if (matches) visible += 1;
    }

    archiveCount.textContent = query
      ? `Showing ${visible} of ${archiveCards.length} projects`
      : `Showing all ${archiveCards.length} projects`;
    archiveEmpty.hidden = visible !== 0;
  });
}
