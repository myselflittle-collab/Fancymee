"""Fancymee sample data: fictional brands, products, wardrobe and outfits (prices in rupees)."""
P = {  # key: (name, brand, price, owned, colour, fabric)
 "shirt":      ("Linen button-down shirt", "Kora Studio", 1299, True, "Wine", "100% linen"),
 "trousers":   ("Wide-leg pleated trousers", "Loom & Lane", 1799, False, "Cream", "Cotton twill"),
 "tote":       ("Woven jute tote", "Patang", 999, True, "Natural", "Jute, cotton lining"),
 "kolhapuri":  ("Kolhapuri flats", "Halfmoon", 1499, True, "Tan", "Vegetable-tanned leather"),
 "white-shirt":("Poplin shirt", "Kora Studio", 1199, True, "White", "Cotton poplin"),
 "jeans":      ("Straight-leg jeans", "Indigo Hour", 2199, True, "Mid blue", "Cotton denim"),
 "sneakers":   ("Court sneakers", "Halfmoon", 2999, True, "White", "Leather"),
 "kurta":      ("Embroidered straight kurta", "Neelam Works", 1649, True, "Sage", "Cotton"),
 "dress":      ("Floral midi dress", "Loom & Lane", 2499, False, "Cream rose", "Cotton voile"),
 "cardigan":   ("Chunky knit cardigan", "Patang", 1599, True, "Dusty pink", "Acrylic-wool"),
 "coord":      ("Linen co-ord set", "Neelam Works", 2899, False, "Mustard", "Linen"),
 "dupatta":    ("Block-print dupatta", "Neelam Works", 899, True, "Indigo rust", "Cotton mulmul"),
 "saree":      ("Silk saree, zari border", "Tilla & Co", 6499, True, "Maroon", "Silk"),
 "jhumkas":    ("Pearl-drop jhumkas", "Tilla & Co", 1299, True, "Gold tone", "Brass, pearl"),
 "juttis":     ("Embroidered juttis", "Halfmoon", 1199, False, "Cream", "Leather"),
 "crossbody":  ("Mini crossbody bag", "Patang", 1899, False, "Tan", "Leather"),
}
def inr(x): return "₹" + f"{x:,}"
def img(k): return f"img/p-{k}.jpg"
def cut(k): return f"img/c-{k}.png"

LOOKS = {
 "commute": dict(name="The Softer Commute", occ="Office · Bengaluru", items=["shirt", "trousers", "tote", "kolhapuri"], weather="24° clear"),
 "christmas": dict(name="Christmas dinner, easy", occ="Dinner · Indiranagar", items=["dress", "cardigan", "crossbody", "kolhapuri"], weather="17° evening"),
 "sangeet": dict(name="Sangeet, Saturday", occ="Wedding · Koramangala", items=["saree", "jhumkas", "juttis"], weather="19° night"),
 "weekend": dict(name="Saturday errands", occ="Casual", items=["white-shirt", "jeans", "sneakers", "tote"], weather="25° sunny"),
 "kurta": dict(name="Kurta Tuesday", occ="Office", items=["kurta", "dupatta", "jeans", "kolhapuri"], weather="23° hazy"),
}
def look_total(k): return sum(P[i][2] for i in LOOKS[k]["items"])
def look_to_buy(k): return [i for i in LOOKS[k]["items"] if not P[i][3]]
