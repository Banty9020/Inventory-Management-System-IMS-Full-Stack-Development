// Basic JavaScript for your inventory app
document.addEventListener('DOMContentLoaded', function() {
    console.log('Inventory app JavaScript loaded!');

    // Example: Add a simple interactive element
    const dashboardButton = document.querySelector('nav a[href="/"]');
    if (dashboardButton) {
        dashboardButton.addEventListener('click', function(event) {
            console.log('Dashboard link clicked!');
            // You could add dynamic content loading or animations here
        });
    }
});