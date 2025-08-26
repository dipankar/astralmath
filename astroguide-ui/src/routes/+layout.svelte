<script>
  import '../app.css'
</script>

<div class="container">
  <header>
    <h1>AstroGuide</h1>
    <nav>
      <a href="/">Home</a>
      <a href="/chart">Chart</a>
      <a href="/compatibility">Compatibility</a>
    </nav>
  </header>
  
  <main>
    <slot />
  </main>
  
  <footer>
    <p>&copy; 2025 AstroGuide. All rights reserved.</p>
  </footer>
</div>

<style>
  .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 1rem;
  }
  
  header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 0;
    border-bottom: 1px solid #eee;
  }
  
  nav a {
    margin-left: 1rem;
    text-decoration: none;
    color: #333;
  }
  
  nav a:hover {
    color: #007bff;
  }
  
  main {
    min-height: 80vh;
    padding: 2rem 0;
  }
  
  footer {
    text-align: center;
    padding: 1rem 0;
    border-top: 1px solid #eee;
    margin-top: 2rem;
  }
</style>