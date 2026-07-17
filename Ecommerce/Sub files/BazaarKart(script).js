function Electronics(){
    window.location.href = "file:///D:/CLG/Projects/Ecommerce%20website/sub files/Electronics.html";
}

function Appliances(){
    window.location.href = "file:///D:/CLG/Projects/Ecommerce%20website/sub files/Appliances.html";
}

function Mobiles(){
    window.location.href = "file:///D:/CLG/Projects/Ecommerce%20website/sub files/Mobiles.html";
}

function Fashions(){
    window.location.href = "file:///D:/CLG/Projects/Ecommerce%20website/sub files/Fashion.html";
}


// Smooth scroll to the top function
function scrolltotop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// Sample functions for category buttons
function All_cat() {
    alert("Showing all categories");
    window.location.href = "file:///D:/CLG/Projects/Ecommerce%20website/sub files/all-categories.html";
}


// Function to handle rating click events
document.querySelectorAll('.star').forEach((star, index) => {
    star.addEventListener('click', () => {
        // Set the rating based on the clicked star index
        document.querySelectorAll('.star').forEach((s, i) => {
            s.style.color = i <= index ? 'lightcoral' : 'gray';
        });
        alert(`Thanks For Rating Us: ${index + 1} star(s)`);
    });
});
