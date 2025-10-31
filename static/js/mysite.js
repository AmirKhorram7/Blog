
// -----------------------------------------------------
// Global JS for Wagtail site
// -----------------------------------------------------

console.log("✅ mysite.js loaded successfully");

// Simple scroll reveal effect for posts
document.addEventListener("DOMContentLoaded", () => {
  const posts = document.querySelectorAll(".blog-post");

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("opacity-100", "translate-y-0");
      }
    });
  }, { threshold: 0.2 });

  posts.forEach(post => {
    post.classList.add("opacity-0", "translate-y-4", "transition", "duration-700");
    observer.observe(post);
  });
});
