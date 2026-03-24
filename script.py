
html_code = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Happy 9th Month Anniversary 💕</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Dancing+Script:wght@400;700&family=Poppins:wght@300;400;600&display=swap');

    :root {
      --pink: #ff6b9d;
      --rose: #ff4d79;
      --lavender: #c084fc;
      --cream: #fff5f7;
      --deep: #2d1b3d;
    }

    * { margin: 0; padding: 0; box-sizing: border-box; }

    body {
      font-family: 'Poppins', sans-serif;
      background: var(--deep);
      overflow-x: hidden;
      min-height: 100vh;
    }

    /* ========== GAME SCREEN ========== */
    #game-screen {
      position: fixed;
      inset: 0;
      background: radial-gradient(ellipse at center, #3d1a5c 0%, #1a0a2e 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      z-index: 9999;
      transition: opacity 0.8s ease, transform 0.8s ease;
    }

    #game-screen.hide {
      opacity: 0;
      transform: scale(1.05);
      pointer-events: none;
    }

    .game-title {
      font-family: 'Dancing Script', cursive;
      font-size: clamp(2rem, 5vw, 3.5rem);
      color: #fff;
      text-align: center;
      margin-bottom: 10px;
      text-shadow: 0 0 30px rgba(255,107,157,0.8);
    }

    .game-subtitle {
      color: #f9a8d4;
      font-size: 1rem;
      margin-bottom: 40px;
      letter-spacing: 1px;
    }

    #hearts-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
      padding: 20px;
    }

    .heart-btn {
      width: 90px;
      height: 90px;
      font-size: 3rem;
      background: rgba(255,107,157,0.15);
      border: 2px solid rgba(255,107,157,0.4);
      border-radius: 50%;
      cursor: pointer;
      transition: transform 0.2s, background 0.3s;
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      overflow: hidden;
    }

    .heart-btn:hover { transform: scale(1.1); background: rgba(255,107,157,0.3); }

    .heart-btn.popped {
      animation: popHeart 0.5s ease forwards;
      pointer-events: none;
    }

    @keyframes popHeart {
      0% { transform: scale(1); }
      30% { transform: scale(1.5); }
      60% { transform: scale(0.8) rotate(20deg); opacity: 0.5; }
      100% { transform: scale(0); opacity: 0; }
    }

    #pop-counter {
      margin-top: 30px;
      color: #f9a8d4;
      font-size: 1rem;
      letter-spacing: 2px;
    }

    #pop-counter span {
      color: var(--pink);
      font-size: 1.4rem;
      font-weight: 600;
    }

    /* ========== MAIN SITE ========== */
    #main-site {
      display: none;
      min-height: 100vh;
    }

    #main-site.show { display: block; }

    #canvas {
      position: fixed;
      top: 0; left: 0;
      width: 100%; height: 100%;
      pointer-events: none;
      z-index: 0;
    }

    .section { position: relative; z-index: 1; }

    /* ========== HERO ========== */
    #hero {
      min-height: 100vh;
      background: linear-gradient(135deg, #1a0a2e 0%, #3d1a5c 50%, #5c1a3d 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 40px 20px;
      position: relative;
      overflow: hidden;
    }

    .hero-emoji {
      font-size: 4rem;
      animation: heartbeat 1.5s ease infinite;
      margin-bottom: 20px;
    }

    @keyframes heartbeat {
      0%, 100% { transform: scale(1); }
      50% { transform: scale(1.15); }
    }

    .hero-title {
      font-family: 'Dancing Script', cursive;
      font-size: clamp(2.5rem, 7vw, 5rem);
      color: #fff;
      text-shadow: 0 0 40px rgba(255,107,157,0.9), 0 0 80px rgba(255,107,157,0.4);
      line-height: 1.2;
      margin-bottom: 15px;
    }

    .hero-sub {
      font-family: 'Playfair Display', serif;
      font-size: clamp(1rem, 2.5vw, 1.4rem);
      color: #f9a8d4;
      letter-spacing: 3px;
      margin-bottom: 40px;
    }

    /* ========== COUNTER ========== */
    .counter-grid {
      display: flex;
      gap: 20px;
      flex-wrap: wrap;
      justify-content: center;
      margin: 30px 0;
    }

    .counter-card {
      background: rgba(255,255,255,0.07);
      border: 1px solid rgba(255,107,157,0.3);
      border-radius: 20px;
      padding: 20px 30px;
      text-align: center;
      backdrop-filter: blur(10px);
      min-width: 100px;
    }

    .counter-num {
      font-size: 2.5rem;
      font-weight: 700;
      color: var(--pink);
      font-family: 'Playfair Display', serif;
      display: block;
    }

    .counter-label {
      color: #c084fc;
      font-size: 0.75rem;
      letter-spacing: 2px;
      text-transform: uppercase;
    }

    /* ========== PHOTO GALLERY ========== */
    #gallery {
      background: linear-gradient(180deg, #1a0a2e 0%, #0d0520 100%);
      padding: 80px 20px;
      text-align: center;
    }

    .section-title {
      font-family: 'Dancing Script', cursive;
      font-size: clamp(2rem, 5vw, 3.5rem);
      color: #fff;
      margin-bottom: 10px;
      text-shadow: 0 0 20px rgba(255,107,157,0.6);
    }

    .section-divider {
      color: var(--pink);
      font-size: 1.5rem;
      letter-spacing: 10px;
      margin-bottom: 50px;
      display: block;
    }

    .gallery-controls {
      display: flex;
      gap: 12px;
      justify-content: center;
      flex-wrap: wrap;
      margin-bottom: 30px;
    }

    .photo-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
      gap: 20px;
      max-width: 1100px;
      margin: 0 auto;
    }

    .photo-card {
      border-radius: 20px;
      overflow: hidden;
      position: relative;
      aspect-ratio: 1;
      background: rgba(255,107,157,0.1);
      border: 2px dashed rgba(255,107,157,0.3);
      cursor: pointer;
      transition: transform 0.3s, box-shadow 0.3s;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .photo-card:hover {
      transform: translateY(-8px) scale(1.02);
      box-shadow: 0 20px 60px rgba(255,107,157,0.4);
    }

    .photo-card img {
      width: 100%; height: 100%;
      object-fit: cover;
      transition: transform 0.5s;
    }

    .photo-card:hover img { transform: scale(1.08); }

    .photo-card .delete-btn {
      position: absolute;
      top: 8px; right: 8px;
      background: rgba(0,0,0,0.6);
      color: #fff;
      border: none;
      border-radius: 50%;
      width: 32px; height: 32px;
      font-size: 0.8rem;
      cursor: pointer;
      opacity: 0;
      transition: opacity 0.2s;
      z-index: 10;
      display: flex; align-items: center; justify-content: center;
    }

    .photo-card:hover .delete-btn { opacity: 1; }

    .photo-placeholder {
      color: rgba(255,107,157,0.5);
      font-size: 3rem;
      flex-direction: column;
      gap: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .photo-placeholder p {
      font-size: 0.75rem;
      color: rgba(255,107,157,0.4);
      letter-spacing: 1px;
    }

    /* ========== STORAGE TOAST ========== */
    #toast {
      position: fixed;
      bottom: 30px; left: 50%;
      transform: translateX(-50%) translateY(100px);
      background: linear-gradient(135deg, #ff6b9d, #c084fc);
      color: white;
      padding: 12px 28px;
      border-radius: 50px;
      font-size: 0.9rem;
      font-weight: 600;
      z-index: 99999;
      transition: transform 0.4s ease;
      white-space: nowrap;
      box-shadow: 0 10px 30px rgba(255,107,157,0.5);
    }

    #toast.show { transform: translateX(-50%) translateY(0); }

    /* ========== LIGHTBOX ========== */
    #lightbox {
      position: fixed;
      inset: 0;
      background: rgba(0,0,0,0.92);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 8888;
      padding: 20px;
    }

    #lightbox.open { display: flex; }

    #lightbox img {
      max-width: 90vw;
      max-height: 85vh;
      border-radius: 15px;
      border: 3px solid var(--pink);
      box-shadow: 0 0 50px rgba(255,107,157,0.5);
    }

    #lightbox-close {
      position: absolute;
      top: 20px; right: 20px;
      font-size: 1.2rem;
      color: #fff;
      cursor: pointer;
      background: rgba(255,107,157,0.4);
      border: none;
      border-radius: 50%;
      width: 44px; height: 44px;
      display: flex; align-items: center; justify-content: center;
    }

    /* ========== LOVE LETTER ========== */
    #letter {
      background: linear-gradient(135deg, #0d0520 0%, #1a0a2e 100%);
      padding: 80px 20px;
      text-align: center;
    }

    .letter-card {
      max-width: 700px;
      margin: 0 auto;
      background: rgba(255,255,255,0.04);
      border: 1px solid rgba(255,107,157,0.2);
      border-radius: 30px;
      padding: 50px 40px;
      backdrop-filter: blur(20px);
      position: relative;
      box-shadow: 0 0 60px rgba(255,107,157,0.1);
    }

    .letter-card::before {
      content: '"';
      font-family: 'Dancing Script', cursive;
      font-size: 10rem;
      color: rgba(255,107,157,0.1);
      position: absolute;
      top: -20px; left: 20px;
      line-height: 1;
    }

    .letter-text {
      font-family: 'Playfair Display', serif;
      font-size: 1.1rem;
      color: #f0d0e0;
      line-height: 2;
      text-align: left;
      position: relative;
      z-index: 1;
    }

    .letter-sign {
      font-family: 'Dancing Script', cursive;
      font-size: 2rem;
      color: var(--pink);
      margin-top: 30px;
      display: block;
      text-align: right;
    }

    /* ========== REASONS ========== */
    #reasons {
      background: linear-gradient(180deg, #1a0a2e 0%, #2d1b3d 100%);
      padding: 80px 20px;
      text-align: center;
    }

    .reasons-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
      gap: 20px;
      max-width: 900px;
      margin: 0 auto;
    }

    .reason-card {
      background: rgba(255,255,255,0.05);
      border: 1px solid rgba(192,132,252,0.3);
      border-radius: 20px;
      padding: 30px 20px;
      transition: transform 0.3s, border-color 0.3s;
    }

    .reason-card:hover {
      transform: translateY(-6px);
      border-color: var(--lavender);
      background: rgba(192,132,252,0.1);
    }

    .reason-icon { font-size: 2.5rem; margin-bottom: 12px; }

    .reason-text {
      color: #e9d5ff;
      font-family: 'Playfair Display', serif;
      font-size: 0.95rem;
      line-height: 1.6;
    }

    /* ========== FOOTER ========== */
    footer {
      background: #0d0520;
      text-align: center;
      padding: 40px 20px;
    }

    .footer-heart {
      font-size: 3rem;
      animation: heartbeat 1.5s ease infinite;
      display: block;
      margin-bottom: 10px;
    }

    .footer-text {
      font-family: 'Dancing Script', cursive;
      color: #f9a8d4;
      font-size: 1.2rem;
    }

    /* ========== BUTTONS ========== */
    .btn {
      color: white;
      border: none;
      padding: 12px 28px;
      border-radius: 50px;
      font-size: 0.95rem;
      cursor: pointer;
      transition: transform 0.2s, box-shadow 0.2s;
      font-family: 'Poppins', sans-serif;
      font-weight: 600;
    }

    .btn-primary {
      background: linear-gradient(135deg, var(--pink), var(--lavender));
      box-shadow: 0 10px 30px rgba(255,107,157,0.4);
    }

    .btn-danger {
      background: rgba(255, 77, 121, 0.2);
      border: 1px solid rgba(255,77,121,0.4);
      color: #ff9abc;
    }

    .btn:hover { transform: translateY(-3px); box-shadow: 0 15px 40px rgba(255,107,157,0.5); }

    #file-input { display: none; }

    /* Scroll animation */
    .fade-in {
      opacity: 0;
      transform: translateY(30px);
      transition: opacity 0.8s ease, transform 0.8s ease;
    }
    .fade-in.visible {
      opacity: 1;
      transform: translateY(0);
    }

    .empty-state {
      grid-column: 1 / -1;
      padding: 60px 20px;
      color: rgba(255,107,157,0.4);
      font-size: 1rem;
      letter-spacing: 1px;
    }

    .empty-state span { font-size: 3rem; display: block; margin-bottom: 15px; }
  </style>
</head>
<body>

<!-- ===== TOAST ===== -->
<div id="toast">📸 Photos saved permanently!</div>

<!-- ===== GAME SCREEN ===== -->
<div id="game-screen">
  <div class="game-title">💌 A Special Surprise Awaits...</div>
  <p class="game-subtitle">Pop all 9 hearts to unlock your surprise!</p>

  <div id="hearts-grid">
    <button class="heart-btn" onclick="popHeart(this)">💗</button>
    <button class="heart-btn" onclick="popHeart(this)">💖</button>
    <button class="heart-btn" onclick="popHeart(this)">💓</button>
    <button class="heart-btn" onclick="popHeart(this)">💝</button>
    <button class="heart-btn" onclick="popHeart(this)">💘</button>
    <button class="heart-btn" onclick="popHeart(this)">💞</button>
    <button class="heart-btn" onclick="popHeart(this)">💕</button>
    <button class="heart-btn" onclick="popHeart(this)">💗</button>
    <button class="heart-btn" onclick="popHeart(this)">💖</button>
  </div>

  <p id="pop-counter">Popped: <span id="pop-count">0</span> / 9</p>
</div>

<!-- ===== LIGHTBOX ===== -->
<div id="lightbox">
  <button id="lightbox-close" onclick="closeLightbox()">✕</button>
  <img id="lightbox-img" src="" alt="Photo" />
</div>

<!-- ===== MAIN SITE ===== -->
<canvas id="canvas"></canvas>
<div id="main-site">

  <!-- HERO -->
  <section id="hero" class="section">
    <div class="hero-emoji">💕</div>
    <div class="hero-title">Happy 9th Month<br/>Anniversary, My Love</div>
    <div class="hero-sub">✨ 9 Months of Magic ✨</div>

    <div class="counter-grid">
      <div class="counter-card">
        <span class="counter-num">9</span>
        <span class="counter-label">Months</span>
      </div>
      <div class="counter-card">
        <span class="counter-num" id="cnt-days">--</span>
        <span class="counter-label">Days</span>
      </div>
      <div class="counter-card">
        <span class="counter-num" id="cnt-hours">--</span>
        <span class="counter-label">Hours</span>
      </div>
      <div class="counter-card">
        <span class="counter-num" id="cnt-mins">--</span>
        <span class="counter-label">Minutes</span>
      </div>
    </div>
  </section>

  <!-- PHOTO GALLERY -->
  <section id="gallery" class="section fade-in">
    <h2 class="section-title">Our Beautiful Memories</h2>
    <span class="section-divider">♥ ♥ ♥</span>

    <div class="gallery-controls">
      <input type="file" id="file-input" multiple accept="image/*" onchange="addPhotos(event)" />
      <button class="btn btn-primary" onclick="document.getElementById('file-input').click()">
        📸 Add Photos
      </button>
      <button class="btn btn-danger" onclick="clearAllPhotos()">
        🗑️ Clear All
      </button>
    </div>

    <div class="photo-grid" id="photo-grid">
      <div class="empty-state">
        <span>📷</span>
        Click "Add Photos" to save your memories here forever
      </div>
    </div>
  </section>

  <!-- LOVE LETTER -->
  <section id="letter" class="section fade-in">
    <h2 class="section-title">A Letter For You</h2>
    <span class="section-divider">♥ ♥ ♥</span>
    <div class="letter-card">
      <p class="letter-text">
        My dearest love,<br/><br/>
        Nine months ago, my world changed completely — the moment you walked into my life.
        Every single day with you feels like a beautiful adventure that I never want to end.
        <br/><br/>
        You are my calm in the storm, my laughter in the silence, and my home no matter
        where we are. I fall in love with you all over again, every single day.
        <br/><br/>
        Here's to 9 months of beautiful memories, and to all the countless ones still to come.
        Thank you for choosing me. Thank you for being you.
        <br/><br/>
        I love you — more than words can say.
      </p>
      <span class="letter-sign">Forever Yours 💕</span>
    </div>
  </section>

  <!-- REASONS -->
  <section id="reasons" class="section fade-in">
    <h2 class="section-title">9 Reasons I Love You</h2>
    <span class="section-divider">♥ ♥ ♥</span>
    <div class="reasons-grid">
      <div class="reason-card"><div class="reason-icon">😊</div><p class="reason-text">Your smile lights up every room you walk into</p></div>
      <div class="reason-card"><div class="reason-icon">🤝</div><p class="reason-text">You always know how to make me feel better</p></div>
      <div class="reason-card"><div class="reason-icon">💪</div><p class="reason-text">Your strength and resilience inspire me every day</p></div>
      <div class="reason-card"><div class="reason-icon">😂</div><p class="reason-text">You make me laugh like nobody else can</p></div>
      <div class="reason-card"><div class="reason-icon">🌙</div><p class="reason-text">You make even ordinary moments feel magical</p></div>
      <div class="reason-card"><div class="reason-icon">💌</div><p class="reason-text">The way you care so deeply about everything</p></div>
      <div class="reason-card"><div class="reason-icon">🌺</div><p class="reason-text">Your kindness that makes the world a better place</p></div>
      <div class="reason-card"><div class="reason-icon">✨</div><p class="reason-text">You believe in me even when I don't believe in myself</p></div>
      <div class="reason-card"><div class="reason-icon">💖</div><p class="reason-text">Simply because you are YOU — my favorite person</p></div>
    </div>
  </section>

  <footer>
    <span class="footer-heart">💗</span>
    <p class="footer-text">Made with all my love • Happy 9 Months Together 🌹</p>
  </footer>

</div>

<script>
  // ============================================================
  //  IndexedDB — Permanent Photo Storage
  // ============================================================
  const DB_NAME    = 'anniversaryDB';
  const DB_VERSION = 1;
  const STORE_NAME = 'photos';
  let db = null;

  function openDB() {
    return new Promise((resolve, reject) => {
      const req = indexedDB.open(DB_NAME, DB_VERSION);
      req.onupgradeneeded = (e) => {
        const database = e.target.result;
        if (!database.objectStoreNames.contains(STORE_NAME)) {
          const store = database.createObjectStore(STORE_NAME, { keyPath: 'id', autoIncrement: true });
          store.createIndex('createdAt', 'createdAt', { unique: false });
        }
      };
      req.onsuccess  = (e) => { db = e.target.result; resolve(db); };
      req.onerror    = (e) => reject(e.target.error);
    });
  }

  function savePhotoToDB(blob, filename) {
    return new Promise((resolve, reject) => {
      const tx    = db.transaction(STORE_NAME, 'readwrite');
      const store = tx.objectStore(STORE_NAME);
      const req   = store.add({ blob, filename, createdAt: Date.now() });
      req.onsuccess = (e) => resolve(e.target.result); // returns new id
      req.onerror   = (e) => reject(e.target.error);
    });
  }

  function getAllPhotosFromDB() {
    return new Promise((resolve, reject) => {
      const tx    = db.transaction(STORE_NAME, 'readonly');
      const store = tx.objectStore(STORE_NAME);
      const req   = store.getAll();
      req.onsuccess = (e) => resolve(e.target.result);
      req.onerror   = (e) => reject(e.target.error);
    });
  }

  function deletePhotoFromDB(id) {
    return new Promise((resolve, reject) => {
      const tx    = db.transaction(STORE_NAME, 'readwrite');
      const store = tx.objectStore(STORE_NAME);
      const req   = store.delete(id);
      req.onsuccess = () => resolve();
      req.onerror   = (e) => reject(e.target.error);
    });
  }

  function clearAllPhotosFromDB() {
    return new Promise((resolve, reject) => {
      const tx    = db.transaction(STORE_NAME, 'readwrite');
      const store = tx.objectStore(STORE_NAME);
      const req   = store.clear();
      req.onsuccess = () => resolve();
      req.onerror   = (e) => reject(e.target.error);
    });
  }

  // ============================================================
  //  RENDER a single photo card from a DB record
  // ============================================================
  function renderPhotoCard(record) {
    const grid = document.getElementById('photo-grid');

    // Remove empty state if present
    const empty = grid.querySelector('.empty-state');
    if (empty) empty.remove();

    const url  = URL.createObjectURL(record.blob);
    const card = document.createElement('div');
    card.className = 'photo-card';
    card.dataset.id = record.id;

    const img = document.createElement('img');
    img.src = url;
    img.alt = record.filename || 'Memory';
    img.onclick = () => openLightbox(url);

    const delBtn = document.createElement('button');
    delBtn.className = 'delete-btn';
    delBtn.textContent = '✕';
    delBtn.title = 'Remove photo';
    delBtn.onclick = async (e) => {
      e.stopPropagation();
      await deletePhotoFromDB(record.id);
      card.remove();
      URL.revokeObjectURL(url);
      showToast('🗑️ Photo removed');
      checkEmpty();
    };

    card.appendChild(img);
    card.appendChild(delBtn);
    grid.appendChild(card);
  }

  function checkEmpty() {
    const grid  = document.getElementById('photo-grid');
    const cards = grid.querySelectorAll('.photo-card');
    if (cards.length === 0) {
      grid.innerHTML = `<div class="empty-state"><span>📷</span>Click "Add Photos" to save your memories here forever</div>`;
    }
  }

  // ============================================================
  //  Load all saved photos on startup
  // ============================================================
  async function loadSavedPhotos() {
    const records = await getAllPhotosFromDB();
    records.forEach(renderPhotoCard);
    if (records.length === 0) checkEmpty();
  }

  // ============================================================
  //  Add new photos — save to IndexedDB then render
  // ============================================================
  async function addPhotos(event) {
    const files = Array.from(event.target.files);
    let saved = 0;
    for (const file of files) {
      const blob   = new Blob([await file.arrayBuffer()], { type: file.type });
      const id     = await savePhotoToDB(blob, file.name);
      renderPhotoCard({ id, blob, filename: file.name });
      saved++;
    }
    event.target.value = ''; // reset input
    showToast(`💾 ${saved} photo${saved > 1 ? 's' : ''} saved permanently!`);
  }

  // ============================================================
  //  Clear all photos
  // ============================================================
  async function clearAllPhotos() {
    if (!confirm('Remove all saved photos? This cannot be undone.')) return;
    await clearAllPhotosFromDB();
    const grid = document.getElementById('photo-grid');
    grid.innerHTML = '';
    checkEmpty();
    showToast('🗑️ All photos cleared');
  }

  // ============================================================
  //  Toast notification
  // ============================================================
  function showToast(msg) {
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 3000);
  }

  // ============================================================
  //  GAME: Pop 9 Hearts
  // ============================================================
  let poppedCount = 0;

  function popHeart(btn) {
    btn.classList.add('popped');
    poppedCount++;
    document.getElementById('pop-count').textContent = poppedCount;
    spawnBurst(btn);
    if (poppedCount === 9) setTimeout(unlockSite, 700);
  }

  function spawnBurst(el) {
    const rect   = el.getBoundingClientRect();
    const emojis = ['💗','💕','✨','🌸','💖'];
    for (let i = 0; i < 6; i++) {
      const p     = document.createElement('div');
      const angle = (i / 6) * 360;
      const dist  = 60 + Math.random() * 40;
      const dx    = Math.cos(angle * Math.PI / 180) * dist;
      const dy    = Math.sin(angle * Math.PI / 180) * dist;
      p.textContent = emojis[Math.floor(Math.random() * emojis.length)];
      p.style.cssText = `position:fixed;left:${rect.left+rect.width/2}px;top:${rect.top+rect.height/2}px;
        font-size:1.5rem;pointer-events:none;z-index:99999;
        transition:transform 0.8s ease,opacity 0.8s ease;`;
      document.body.appendChild(p);
      requestAnimationFrame(() => {
        p.style.transform = `translate(${dx}px,${dy}px) scale(0)`;
        p.style.opacity   = '0';
      });
      setTimeout(() => p.remove(), 900);
    }
  }

  function unlockSite() {
    document.getElementById('game-screen').classList.add('hide');
    const main = document.getElementById('main-site');
    main.classList.add('show');
    startParticles();
    startCounter();
    observeFadeIns();
    loadSavedPhotos();           // ← load from IndexedDB
    setTimeout(() => document.getElementById('game-screen').remove(), 1000);
  }

  // ============================================================
  //  Canvas Floating Particles
  // ============================================================
  const canvas = document.getElementById('canvas');
  const ctx    = canvas.getContext('2d');
  let   particles = [];

  function resizeCanvas() { canvas.width = window.innerWidth; canvas.height = window.innerHeight; }
  window.addEventListener('resize', resizeCanvas);
  resizeCanvas();

  function createParticle() {
    return {
      x: Math.random() * canvas.width,
      y: canvas.height + 20,
      size: 10 + Math.random() * 15,
      speedY: 0.5 + Math.random() * 1.5,
      speedX: (Math.random() - 0.5) * 1,
      opacity: 0.6 + Math.random() * 0.4,
      rotation: Math.random() * 360,
      rotSpeed: (Math.random() - 0.5) * 2,
      emoji: ['💗','💕','💖','🌸','✨','💞'][Math.floor(Math.random()*6)]
    };
  }

  function startParticles() {
    for (let i = 0; i < 15; i++) {
      particles.push(createParticle());
      particles[i].y = Math.random() * canvas.height;
    }
    animateParticles();
  }

  function animateParticles() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (Math.random() < 0.05) particles.push(createParticle());
    particles = particles.filter((p, i) => {
      p.y -= p.speedY; p.x += p.speedX; p.rotation += p.rotSpeed;
      ctx.save();
      ctx.globalAlpha = p.opacity;
      ctx.translate(p.x, p.y);
      ctx.rotate((p.rotation * Math.PI) / 180);
      ctx.font = `${p.size}px serif`;
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText(p.emoji, 0, 0);
      ctx.restore();
      return !(p.y < -30 || p.x < -50 || p.x > canvas.width + 50);
    });
    requestAnimationFrame(animateParticles);
  }

  // ============================================================
  //  Live Counter
  // ============================================================
  function startCounter() {
    // *** Change this to your real anniversary start date ***
    const startDate = new Date('2025-06-25T00:00:00');
    function update() {
      const diff = Date.now() - startDate;
      document.getElementById('cnt-days').textContent  = Math.floor(diff / 86400000);
      document.getElementById('cnt-hours').textContent = Math.floor((diff % 86400000) / 3600000);
      document.getElementById('cnt-mins').textContent  = Math.floor((diff % 3600000) / 60000);
    }
    update();
    setInterval(update, 60000);
  }

  // ============================================================
  //  Lightbox
  // ============================================================
  function openLightbox(src) {
    document.getElementById('lightbox-img').src = src;
    document.getElementById('lightbox').classList.add('open');
  }

  function closeLightbox() { document.getElementById('lightbox').classList.remove('open'); }

  document.getElementById('lightbox').addEventListener('click', function(e) {
    if (e.target === this) closeLightbox();
  });

  // ============================================================
  //  Scroll Fade-in
  // ============================================================
  function observeFadeIns() {
    const obs = new IntersectionObserver((entries) => {
      entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); });
    }, { threshold: 0.15 });
    document.querySelectorAll('.fade-in').forEach(el => obs.observe(el));
  }

  // ============================================================
  //  INIT — open DB immediately so it's ready
  // ============================================================
  openDB().catch(console.error);
</script>

</body>
</html>'''

with open('output/anniversary.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

print(f"Updated file saved! Size: {len(html_code):,} characters")
