document.addEventListener('DOMContentLoaded', () => {
    const scheduleContainer = document.getElementById('scheduleContainer');
    const searchInput = document.getElementById('searchInput');
    const categoryFilter = document.getElementById('categoryFilter');
    
    let debounceTimer;

    // Fetch and populate categories
    fetch('/api/categories')
        .then(res => res.json())
        .then(data => {
            data.categories.forEach(cat => {
                const option = document.createElement('option');
                option.value = cat.toLowerCase();
                option.textContent = cat;
                categoryFilter.appendChild(option);
            });
        });

    // Fetch and render schedule
    const fetchSchedule = (query = '', category = '') => {
        scheduleContainer.innerHTML = '<div class="loader"><div class="spinner"></div><div>Loading schedule...</div></div>';
        
        let url = `/api/schedule?q=${encodeURIComponent(query)}`;
        if (category) {
            url += `&category=${encodeURIComponent(category)}`;
        }
        
        fetch(url)
            .then(res => res.json())
            .then(data => {
                renderSchedule(data.schedule);
            })
            .catch(err => {
                console.error("Error fetching schedule", err);
                scheduleContainer.innerHTML = '<div class="no-results">Failed to load schedule.</div>';
            });
    };

    const renderSchedule = (items) => {
        scheduleContainer.innerHTML = '';
        
        if (items.length === 0) {
            scheduleContainer.innerHTML = '<div class="no-results">No events found matching your criteria.</div>';
            return;
        }

        items.forEach((item, index) => {
            const card = document.createElement('div');
            card.className = `schedule-card ${item.type === 'break' ? 'type-break' : ''}`;
            card.style.animationDelay = `${index * 0.05}s`;

            let speakersHtml = '';
            if (item.speaker_details && item.speaker_details.length > 0) {
                speakersHtml = `<div class="speakers-list">`;
                item.speaker_details.forEach(speaker => {
                    const initials = `${speaker.first_name[0]}${speaker.last_name[0]}`;
                    speakersHtml += `
                        <div class="speaker">
                            <div class="speaker-avatar">${initials}</div>
                            <div class="speaker-info">
                                <span class="speaker-name">${speaker.first_name} ${speaker.last_name}</span>
                                <a href="${speaker.linkedin}" target="_blank" class="speaker-link">LinkedIn</a>
                            </div>
                        </div>
                    `;
                });
                speakersHtml += `</div>`;
            }

            card.innerHTML = `
                <div class="card-time">${item.time}</div>
                <div class="card-content">
                    <div class="card-category">${item.category}</div>
                    <h3 class="card-title">${item.title}</h3>
                    <p class="card-desc">${item.description}</p>
                    ${speakersHtml}
                </div>
            `;
            
            scheduleContainer.appendChild(card);
        });
    };

    // Initial load
    fetchSchedule();

    // Event listeners
    const triggerSearch = () => {
        const query = searchInput.value;
        const category = categoryFilter.value;
        
        fetchSchedule(query, category);
    };

    searchInput.addEventListener('input', () => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {
            triggerSearch();
        }, 300);
    });

    categoryFilter.addEventListener('change', () => {
        triggerSearch();
    });
});
