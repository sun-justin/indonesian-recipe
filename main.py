"""Write one perfect Indonesian recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

ENTRY = """RENDANG DAGING SAPI — Padang, West Sumatra

Beef turned almost black, slick with spiced oil, so tender it yields to a spoon. Slow-cooked in coconut milk until the sauce turns to a fragrant, caramelised paste — rich, gently hot, deeply savoury.

Serves 4. 500 g beef chuck, cut in 4 cm cubes. 400 ml coconut milk. 2 stalks lemongrass, bruised. 3 kaffir lime leaves. 1 turmeric leaf, torn. 2 tbsp tamarind water. 1 tbsp palm sugar. Salt.

Spice paste (blend smooth): 8 shallots, 5 garlic cloves, 5 dried red chillies (soaked), 3 cm ginger, 3 cm galangal, 3 cm turmeric, 1 tsp coriander, 1/2 tsp cumin.

Simmer the paste in the coconut milk 10 min over medium heat until fragrant and the oil separates. Add the beef, lemongrass, leaves, tamarind and palm sugar. Cook on low — a bare simmer — uncovered, 2 1/2–3 hours, stirring every 15 min, until the sauce turns mahogany, the oil splits, and a fork sinks in with no resistance. Season with salt. Rest 10 minutes. Serve with steamed rice."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
