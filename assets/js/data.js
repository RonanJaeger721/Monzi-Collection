/* Single source of truth for Monzi Collection content (from Danai's WhatsApp brief, 20 Dec 2026). */
window.MONZI = {
  // TODO: confirm the public Monzi WhatsApp number with Danai. Empty = WhatsApp lets the visitor choose a chat.
  whatsapp: "",
  brands: {
    hills: { name: "Monzi Hills", line: "Stay Beautifully.", url: "monzi-hills.html" },
    botanica: { name: "Monzi Botanica", line: "Glow Naturally.", url: "monzi-botanica.html" },
    living: { name: "Monzi Living", line: "Live Beautifully.", url: "monzi-living.html" }
  },
  experiences: [
    { id: "weddings", name: "Weddings", img: "assets/img/wedding-floral.webp", intro: "Say I do in a place where love meets breathtaking views.",
      items: ["Ceremony and reception settings", "Customised wedding packages", "Bridal preparation suites", "Exclusive use of the estate"] },
    { id: "stay", name: "Accommodation", img: "assets/img/chalet.webp", intro: "Seven private luxury chalets, each with a story of its own.",
      items: ["7 private luxury chalets", "En-suite bedrooms", "Scenic views and private decks", "Gourmet in-room meals"] },
    { id: "spa", name: "Spa & Wellness", img: "assets/img/x-spa.webp", intro: "Rejuvenate your mind, body and soul with signature treatments and holistic wellness.",
      items: ["Massages and body therapies", "Facials and treatments", "Relaxation spaces", "Wellness consultations"] },
    { id: "retreats", name: "Wellness Retreats", img: "assets/img/x-yoga.webp", intro: "Restore, recharge and reconnect.",
      items: ["Yoga and meditation", "Fitness and movement", "Nutrition and lifestyle workshops", "Custom group and private retreats"] },
    { id: "cave", name: "Cave Rock Bar & Lounge", img: "assets/img/cave-lounge.webp", intro: "Where firelight, stone, music and great company meet.",
      items: ["Signature cocktails and fine wines", "Live acoustic sessions", "Sunset hours and themed nights", "Private celebrations"] },
    { id: "dining", name: "Signature Dining", img: "assets/img/garden-dining-circle.webp", intro: "Locally inspired cuisine with panoramic views and unforgettable flavours.",
      items: ["Farm-to-table dining experiences", "Fine dining experiences", "Sunday celebration brunches", "Wine pairings and curated menus"] }
  ],
  botanica: [
    { cat: "hair", name: "Root Revival Shampoo", for: "For cleansing, strengthening and healthy scalp care.", ing: ["Rosemary", "Aloe Vera", "Baobab Extract", "Green Tea"], line: "Healthy hair begins at the root." },
    { cat: "hair", name: "Silk Veil Conditioner", for: "For softness, detangling, shine and moisture.", ing: ["Shea Butter", "Marula Oil", "Coconut Milk"], line: "Smooth. Soft. Effortless." },
    { cat: "hair", name: "Crown Elixir Hair Oil", for: "For hair growth support, shine, moisture and frizz control.", ing: ["Baobab Oil", "Castor Oil", "Rosemary Oil", "Argan Oil"], line: "Liquid gold for your crown." },
    { cat: "hair", name: "Velvet Repair Hair Mask", for: "For deep repair and hydration.", ing: ["Avocado Butter", "Honey", "Marula Oil", "Keratin"], line: "Restore beauty strand by strand." },
    { cat: "hair", name: "Scalp Renewal Serum", for: "For dry scalp, scalp comfort and fuller-looking hair.", ing: ["Rosemary", "Peppermint", "Aloe Vera", "Niacinamide"], line: "Nourish the soil. Grow the crown." },
    { cat: "hair", name: "Leave-In Silk Mist", for: "For daily moisture, detangling and protection.", ing: ["Coconut Water", "Aloe Vera", "Marula Oil"], line: "Moisture that stays with you." },
    { cat: "hair", name: "Heat Shield Spray", for: "For protection during blow-drying and styling.", ing: ["Argan Oil", "Rice Protein", "Vitamin E"], line: "Style beautifully. Protect naturally." },
    { cat: "skin", name: "Radiant Cleanser", for: "Gently removes impurities while maintaining natural moisture.", ing: ["Green Tea", "Aloe Vera", "Chamomile"] },
    { cat: "skin", name: "Botanical Face Oil", for: "Nourishes, balances and restores a natural glow.", ing: ["Marula Oil", "Jojoba Oil", "Vitamin E"] },
    { cat: "skin", name: "Renewing Face Cream", for: "Hydrates, firms and revitalises skin.", ing: ["Baobab Oil", "Shea Butter", "Hyaluronic Acid"] },
    { cat: "skin", name: "Exfoliating Face Scrub", for: "Polishes, unclogs pores and reveals fresh skin.", ing: ["Bamboo Powder", "Sugar Cane", "Papaya Enzymes"] },
    { cat: "skin", name: "Brightening Serum", for: "Fades dark spots and evens skin tone.", ing: ["Vitamin C", "Niacinamide", "Licorice Root"] },
    { cat: "body", name: "Nourishing Body Wash", for: "Cleanses, refreshes and softens.", ing: [] },
    { cat: "body", name: "Body Butter", for: "Deeply moisturises and restores elasticity.", ing: [] },
    { cat: "body", name: "Room & Linen Mist", for: "Brings nature's calm to your space.", ing: [] },
    { cat: "body", name: "Botanical Candle", for: "Creates a peaceful, relaxing atmosphere.", ing: [] }
  ],
  living: [
    { col: "The Hills Collection", tag: "Inspired by Monzi Hills.", items: [
      { name: "The Signature Hill Sofa", img: "hill-sofa", d: "Premium 3-seater sofa with linen upholstery, deep cushions and a solid hardwood frame.", dim: "W 240 · D 100 · H 85 cm", best: true },
      { name: "The Valley Accent Chair", img: "valley-chair", d: "Luxury occasional chair for bedrooms, reading corners, lodges and offices.", dim: "W 75 · D 80 · H 85 cm" },
      { name: "The Panorama Coffee Table", img: "panorama-table", d: "Solid wood statement table with organic curves and a natural timber grain.", dim: "W 120 · D 80 · H 40 cm" },
      { name: "The Vista TV Console", img: "vista-console", d: "Premium entertainment unit with hidden storage and open shelving.", dim: "W 200 · D 45 · H 60 cm" } ] },
    { col: "The Heritage Bedroom Collection", tag: "Rest. Rejuvenate. Feel at home.", items: [
      { name: "The Monzi Estate Bed", img: "estate-bed", d: "Signature king-size bed with upholstered headboard and premium timber frame.", dim: "W 200 · L 220 · H 140 cm", best: true },
      { name: "The Sunrise Bedside Tables", img: "sunrise-bedside", d: "Matching pair with soft-close drawers and brass accents.", dim: "W 60 · D 40 · H 60 cm" },
      { name: "The Hillcrest Dresser", img: "hillcrest-dresser", d: "Luxury dresser with mirror. Elegant storage and timeless design.", dim: "W 120 · D 45 · H 80 cm" },
      { name: "The Retreat Bench", img: "retreat-bench", d: "Perfect for luxury bedrooms and lodge suites.", dim: "W 140 · D 40 · H 45 cm" } ] },
    { col: "The Gathering Collection", tag: "Good food. Great company. Beautiful spaces.", items: [
      { name: "The Monzi Harvest Table", img: "harvest-table", d: "Solid wood dining table. Seats 8 to 12.", dim: "W 240 · D 100 · H 76 cm", best: true },
      { name: "The Estate Dining Chair", img: "estate-chair", d: "Elegant upholstered dining chair with a timeless design.", dim: "W 55 · D 60 · H 90 cm" },
      { name: "The Orchard Sideboard", img: "orchard-sideboard", d: "Dining room storage cabinet with display shelving.", dim: "W 180 · D 45 · H 85 cm" } ] },
    { col: "The Lodge Collection", tag: "Rustic luxury. Modern comfort.", items: [
      { name: "The Ember Lounge Chair", img: "ember-chair", d: "Leather upholstery with a rustic luxury design.", dim: "W 80 · D 85 · H 75 cm" },
      { name: "The Cave Side Table", img: "cave-side-table", d: "Natural stone-inspired occasional table.", dim: "W 50 · D 50 · H 50 cm" },
      { name: "The Ember Bar Cabinet", img: "ember-cabinet", d: "Luxury drinks cabinet for home bars and entertainment spaces.", dim: "W 100 · D 45 · H 160 cm" } ] }
  ],
  decor: ["Botanical Vases", "Artisan Mirrors", "Luxury Throws", "Candle Collection", "Fragrance Diffusers", "Woven Baskets", "Statement Wall Art", "Heritage Rugs"]
};
