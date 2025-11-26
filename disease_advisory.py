"""
Complete Disease Advisory Database
Comprehensive information for ALL 25 plant diseases with accurate treatment recommendations
Based on PlantVillage dataset structure
"""

DISEASE_DATABASE = {
    # ========== APPLE DISEASES (4 classes) ==========
    "Apple___Apple_scab": {
        "plant": "Apple",
        "disease": "Apple Scab",
        "severity": "Moderate to High",
        "pathogen": "Venturia inaequalis (Fungus)",
        "symptoms": "Dark, olive-green to black spots on leaves and fruits. Leaves may become distorted, yellowed, and drop prematurely. Fruits develop corky, scab-like lesions.",
        "causes": "Fungal infection that thrives in cool, wet spring weather. Spreads through windborne ascospores from infected fallen leaves. Humidity above 90% and temperatures between 12-24°C favor infection.",
        "immediate_actions": [
            "Remove and destroy all fallen leaves and infected fruits",
            "Prune trees to improve air circulation",
            "Apply protective fungicide immediately"
        ],
        "treatment": [
            "Apply fungicides like Captan (2-3 g/L) or Myclobutanil at 7-14 day intervals",
            "Use Mancozeb 75% WP at 2.5 g/L during active infection",
            "Spray Bordeaux mixture (1%) during dormant season",
            "Continue treatment until 2 weeks after symptoms disappear",
            "Ensure good coverage on both leaf surfaces"
        ],
        "prevention": [
            "Plant resistant varieties like Liberty, Enterprise, or Pristine",
            "Maintain 15-20 feet spacing between trees",
            "Apply preventive fungicide sprays in early spring before bud break",
            "Remove fallen leaves and mummified fruits regularly",
            "Avoid overhead irrigation; water at tree base",
            "Improve soil drainage and air circulation"
        ],
        "organic_solutions": [
            "Neem oil spray (5 ml/L) every 10-14 days",
            "Copper-based fungicides (Copper oxychloride 50% WP at 3 g/L)",
            "Sulfur-based sprays (Wettable sulfur 80% WP at 2 g/L)",
            "Bacillus subtilis biological fungicide"
        ],
        "when_to_treat": "Early spring before symptoms appear; continue through growing season",
        "weather_conditions": "Most active in cool, wet conditions (12-24°C with high humidity)"
    },
    
    "Apple___Black_rot": {
        "plant": "Apple",
        "disease": "Black Rot",
        "severity": "High",
        "pathogen": "Botryosphaeria obtusa (Fungus)",
        "symptoms": "Brown leaf spots with concentric rings (frog-eye pattern). Fruit rot with black, sunken lesions. Cankers on branches with reddish-brown margins.",
        "causes": "Fungal pathogen that enters through wounds. Thrives in warm, humid weather. Overwinters in cankers and mummified fruits. Active at 20-27°C with wet conditions.",
        "immediate_actions": [
            "Remove all mummified fruits from tree and ground",
            "Prune out infected branches 15cm below visible canker",
            "Destroy all infected plant material by burning"
        ],
        "treatment": [
            "Apply fungicides containing Captan or Thiophanate-methyl",
            "Use Tebuconazole 25% EC at 1 ml/L at first signs",
            "Spray Copper oxychloride 50% WP at 3 g/L",
            "Apply at 10-14 day intervals during infection period",
            "Treat wounds with bordeaux paste"
        ],
        "prevention": [
            "Prune trees during dry weather to minimize infection",
            "Remove all cankers on branches during dormant season",
            "Apply dormant season lime-sulfur spray",
            "Maintain tree vigor with proper fertilization (NPK 10:10:10)",
            "Avoid wounding trees during cultivation",
            "Harvest fruits at proper maturity to reduce infection"
        ],
        "organic_solutions": [
            "Bordeaux mixture (1%) as preventive spray",
            "Lime sulfur spray during dormant season",
            "Bacillus subtilis-based products",
            "Copper soap fungicides"
        ],
        "when_to_treat": "Start at pink bud stage; continue through harvest",
        "weather_conditions": "Most severe in warm, wet weather (20-27°C)"
    },
    
    "Apple___Cedar_apple_rust": {
        "plant": "Apple",
        "disease": "Cedar Apple Rust",
        "severity": "Moderate",
        "pathogen": "Gymnosporangium juniperi-virginianae (Fungus)",
        "symptoms": "Bright orange-yellow spots on upper leaf surface. Small tubes (aecia) on lower leaf surface. Premature leaf drop. Fruit may develop orange lesions.",
        "causes": "Requires both apple and cedar (juniper) trees to complete life cycle. Spreads from cedar galls in spring during wet weather. Most active at 18-24°C with rain.",
        "immediate_actions": [
            "Remove nearby cedar/juniper trees if possible (within 100m radius)",
            "Apply fungicide at first sign of symptoms",
            "Collect and destroy infected leaves"
        ],
        "treatment": [
            "Apply Myclobutanil at 0.5 ml/L every 7-10 days",
            "Use Propiconazole 25% EC at 1 ml/L",
            "Spray Mancozeb 75% WP at 2.5 g/L alternating with triazole fungicides",
            "Begin treatment at tight cluster stage",
            "Continue through petal fall and early fruit development"
        ],
        "prevention": [
            "Plant rust-resistant apple varieties (Enterprise, Liberty, Redfree)",
            "Maintain distance of at least 100 meters from cedar trees",
            "Apply preventive fungicides in early spring",
            "Prune to improve air circulation",
            "Remove galls from nearby cedar trees in winter"
        ],
        "organic_solutions": [
            "Sulfur sprays (80% WP at 2 g/L) - apply before symptoms appear",
            "Neem oil (5 ml/L) as preventive measure",
            "Copper fungicides (3 g/L) in early spring"
        ],
        "when_to_treat": "Early spring when temperature reaches 10°C with rain forecast",
        "weather_conditions": "Infection occurs during rainy spring weather (18-24°C)"
    },
    
    "Apple___healthy": {
        "plant": "Apple",
        "disease": "Healthy Plant",
        "severity": "None",
        "symptoms": "Vibrant green leaves, no spots or discoloration. Healthy fruit development. Strong tree structure.",
        "care_tips": [
            "Water deeply once a week (40-50 L per tree)",
            "Apply balanced fertilizer NPK 10:10:10 in early spring",
            "Prune during dormant season to maintain shape",
            "Monitor regularly for early disease detection",
            "Maintain mulch layer 5-8 cm thick around base",
            "Thin fruits to 15-20 cm apart for better size"
        ],
        "seasonal_care": {
            "Spring": "Apply fertilizer, prune dead wood, spray preventive fungicides",
            "Summer": "Regular watering, pest monitoring, fruit thinning",
            "Fall": "Harvest fruits, clean up fallen leaves, apply lime if needed",
            "Winter": "Dormant pruning, dormant oil spray, protect from frost"
        }
    },
    
    # ========== CORN DISEASES (4 classes) ==========
    "Corn___Cercospora_leaf_spot_Gray_leaf_spot": {
        "plant": "Corn (Maize)",
        "disease": "Gray Leaf Spot",
        "severity": "Moderate to High",
        "pathogen": "Cercospora zeae-maydis (Fungus)",
        "symptoms": "Long, rectangular gray to tan lesions parallel to leaf veins. Lesions may coalesce causing severe blight. Lower leaves affected first.",
        "causes": "Fungal disease favored by warm (22-30°C), humid weather with heavy dew. Spreads through wind and rain splash. Overwinters in crop residue.",
        "immediate_actions": [
            "Scout fields regularly and identify infected plants early",
            "Avoid overhead irrigation if disease is present",
            "Apply fungicide at first symptoms if yield loss expected"
        ],
        "treatment": [
            "Apply Azoxystrobin 23% SC at 1 ml/L when disease first appears",
            "Use Propiconazole 25% EC at 1 ml/L",
            "Spray Chlorothalonil 75% WP at 2 g/L",
            "Make 2-3 applications at 10-14 day intervals",
            "Treat before tasseling for best protection"
        ],
        "prevention": [
            "Plant resistant hybrids with GLS resistance rating",
            "Practice 2-3 year crop rotation with non-host crops",
            "Maintain optimal plant spacing (60-75 cm rows)",
            "Deep plowing to bury crop residue",
            "Avoid excessive nitrogen fertilization",
            "Ensure good field drainage"
        ],
        "organic_solutions": [
            "Neem-based products (Azadirachtin 1500 ppm at 3 ml/L)",
            "Copper oxychloride 50% WP at 3 g/L",
            "Bacillus subtilis strain QST 713",
            "Remove and compost infected plant debris"
        ],
        "when_to_treat": "Begin monitoring at V5-V6 stage; treat at 5-10% leaf area affected",
        "weather_conditions": "Most severe in prolonged humid, warm weather (22-30°C)"
    },
    
    "Corn___Common_rust": {
        "plant": "Corn (Maize)",
        "disease": "Common Rust",
        "severity": "Low to Moderate",
        "pathogen": "Puccinia sorghi (Fungus)",
        "symptoms": "Small, circular to elongate cinnamon-brown pustules (uredinia) on both leaf surfaces. Pustules may rupture releasing rust-colored spores.",
        "causes": "Fungal disease requiring living plant tissue. Develops in cool (16-22°C), humid conditions. Spores spread by wind. Cannot overwinter in cold climates.",
        "immediate_actions": [
            "Monitor fields when temperatures drop below 24°C with humidity",
            "Scout lower leaves first as infection starts there",
            "Apply fungicide if rust appears before tasseling"
        ],
        "treatment": [
            "Apply Propiconazole 25% EC at 1 ml/L",
            "Use Tebuconazole 25% EC at 1 ml/L",
            "Spray Mancozeb 75% WP at 2.5 g/L for prevention",
            "Usually one application is sufficient",
            "Treat during vegetative stages for maximum benefit"
        ],
        "prevention": [
            "Plant rust-resistant hybrids",
            "Use appropriate planting dates to avoid cool, humid periods",
            "Maintain balanced nutrition, avoid excess nitrogen",
            "Ensure adequate plant spacing for air circulation",
            "Monitor weather and disease forecasts"
        ],
        "organic_solutions": [
            "Sulfur-based fungicides (3 g/L)",
            "Neem oil spray (5 ml/L)",
            "Trichoderma-based bio-fungicides",
            "Plant resistant varieties as primary control"
        ],
        "when_to_treat": "If rust appears before silking on susceptible hybrids",
        "weather_conditions": "Favored by cool nights (16-22°C) with morning dew"
    },
    
    "Corn___Northern_Leaf_Blight": {
        "plant": "Corn (Maize)",
        "disease": "Northern Leaf Blight",
        "severity": "Moderate to High",
        "pathogen": "Exserohilum turcicum (Fungus)",
        "symptoms": "Long (7-15 cm), elliptical, grayish-green to tan lesions on leaves. Lesions may join together causing extensive blighting. Starts on lower leaves and moves upward.",
        "causes": "Fungal disease thriving in moderate temperatures (18-27°C) with high humidity. Spreads by wind-borne spores. Overwinters in corn residue.",
        "immediate_actions": [
            "Scout fields starting at V5-V6 growth stage",
            "Note lesion location and percentage of leaf area affected",
            "Apply fungicide if lesions reach ear leaf before pollination"
        ],
        "treatment": [
            "Apply Azoxystrobin + Propiconazole at recommended rates",
            "Use Pyraclostrobin + Metconazole combination",
            "Spray Mancozeb 75% WP at 2.5 g/L as protectant",
            "Apply at VT-R1 stage for best results",
            "May require second application 14 days later in severe cases"
        ],
        "prevention": [
            "Plant hybrids with NLB resistance ratings",
            "Practice minimum 1-year rotation out of corn",
            "Till or shred stalks after harvest",
            "Avoid planting in fields with heavy residue",
            "Maintain balanced fertilization",
            "Plant at recommended population densities"
        ],
        "organic_solutions": [
            "Copper-based fungicides (3 g/L)",
            "Bacillus subtilis products",
            "Burn or remove crop residues",
            "Green manure crops in rotation"
        ],
        "when_to_treat": "When lesions appear on 3rd leaf below ear leaf before pollination",
        "weather_conditions": "Active in moderate temps (18-27°C) with prolonged leaf wetness"
    },
    
    "Corn___healthy": {
        "plant": "Corn (Maize)",
        "disease": "Healthy Plant",
        "severity": "None",
        "symptoms": "Dark green leaves, strong stalk, normal ear development. No lesions or discoloration.",
        "care_tips": [
            "Maintain soil pH 6.0-6.8 for optimal nutrient uptake",
            "Apply nitrogen in split doses: 50% at planting, 50% at V6-V8",
            "Ensure adequate phosphorus for root development",
            "Water deeply but infrequently (25-30 mm per week)",
            "Scout regularly for pests and diseases",
            "Control weeds during first 4-6 weeks"
        ],
        "fertilization": {
            "Basal": "NPK 20:20:0 at 250 kg/ha",
            "Top_dressing_1": "Urea at V4-V6 stage (100 kg/ha)",
            "Top_dressing_2": "Urea at V8-V10 stage (100 kg/ha)"
        }
    },
    
    # ========== GRAPE DISEASES (3 classes) ==========
    "Grape___Black_rot": {
        "plant": "Grape",
        "disease": "Black Rot",
        "severity": "High",
        "pathogen": "Guignardia bidwellii (Fungus)",
        "symptoms": "Circular tan lesions with dark margins on leaves. Young berries show light brown spots, mature berries shrivel into hard black mummies. Cane lesions appear as sunken areas.",
        "causes": "Fungal disease requiring moisture for infection. Thrives at 20-25°C with rain or humidity above 85%. Overwinters in mummified berries and cankers.",
        "immediate_actions": [
            "Remove all mummified berries from vines and ground",
            "Prune out cankered canes during dormant season",
            "Apply fungicide immediately when symptoms appear"
        ],
        "treatment": [
            "Apply Mancozeb 75% WP at 2.5 g/L from early growth",
            "Use Myclobutanil 10% WP at 1 g/L at 2-week intervals",
            "Spray Copper oxychloride 50% WP at 3 g/L",
            "Begin at bud break and continue through fruit development",
            "Critical periods: pre-bloom, post-bloom, and berry set"
        ],
        "prevention": [
            "Remove mummies and prune out cankers before spring",
            "Maintain vine canopy to allow air circulation",
            "Avoid overhead irrigation, especially during flowering",
            "Apply preventive fungicides before rain events",
            "Space vines adequately (1.5-2 m in row)",
            "Remove leaf debris and practice good sanitation"
        ],
        "organic_solutions": [
            "Bordeaux mixture (1%) applied from bud break",
            "Potassium bicarbonate (5 g/L) as preventive",
            "Copper soap fungicides",
            "Sulfur dust or spray (80% WP at 3 g/L)"
        ],
        "when_to_treat": "Start at bud swell; critical during bloom to 4 weeks post-bloom",
        "weather_conditions": "High risk during warm, wet spring weather (20-25°C with rain)"
    },
    
    "Grape___Esca_(Black_Measles)": {
        "plant": "Grape",
        "disease": "Esca (Black Measles)",
        "severity": "High",
        "pathogen": "Complex of fungi including Phaeomoniella, Phaeoacremonium",
        "symptoms": "Tiger-stripe pattern on leaves (yellow discoloration between veins). Dark spots on berries just before ripening. Wood discoloration (brown or black streaking). Sudden vine death (apoplexy).",
        "causes": "Complex of wood-infecting fungi entering through pruning wounds. Stressed vines more susceptible. No cure once established in wood.",
        "immediate_actions": [
            "Remove symptomatic berries and leaves",
            "Mark affected vines for monitoring",
            "Reduce vine stress through proper irrigation and nutrition"
        ],
        "treatment": [
            "No effective chemical cure exists",
            "Protect pruning wounds with fungicide paint or paste",
            "Apply Trichoderma-based products to wounds",
            "Remove severely affected vines to prevent spread",
            "Surgery: remove infected wood and retrain from healthy tissue"
        ],
        "prevention": [
            "Prune during dry weather when temperatures below 10°C",
            "Disinfect pruning tools with 10% bleach solution between vines",
            "Seal large pruning wounds immediately with protective paint",
            "Maintain vine health through proper nutrition and water",
            "Avoid over-cropping which stresses vines",
            "Use disease-free planting material"
        ],
        "organic_solutions": [
            "Trichoderma species applied to pruning wounds",
            "Propolis and chitosan-based wound protectants",
            "Maintain soil biology with compost and cover crops",
            "Biodynamic preparations to improve vine health"
        ],
        "when_to_treat": "Prevention through proper pruning practices is key",
        "weather_conditions": "More severe following drought stress or heat waves"
    },
    
    "Grape___healthy": {
        "plant": "Grape",
        "disease": "Healthy Plant",
        "severity": "None",
        "symptoms": "Healthy green foliage, proper fruit set and development. Strong cane growth. No leaf discoloration or fruit damage.",
        "care_tips": [
            "Prune during dormancy to 8-12 buds per cane",
            "Maintain balanced fertilization: NPK 20:20:20",
            "Water deeply 25-30mm per week during growing season",
            "Train vines on trellis for air circulation",
            "Thin clusters to 1 per shoot for quality",
            "Monitor for pests and diseases weekly"
        ],
        "seasonal_care": {
            "Spring": "Bud break to bloom - apply fungicides, fertilize",
            "Summer": "Fruit development - maintain water, leaf removal for air flow",
            "Fall": "Harvest, post-harvest fertilization if needed",
            "Winter": "Dormant pruning, remove old canes, check trellis"
        }
    },
    
    # ========== PEACH DISEASES (2 classes) ==========
    "Peach___Bacterial_spot": {
        "plant": "Peach",
        "disease": "Bacterial Spot",
        "severity": "High",
        "pathogen": "Xanthomonas campestris pv. pruni (Bacteria)",
        "symptoms": "Small, dark purple to black spots on leaves with yellow halos. Leaves may become yellowed and drop. Fruit shows small, dark, sunken lesions. Severe defoliation weakens tree.",
        "causes": "Bacterial pathogen spread by rain splash and wind. Enters through natural openings and wounds. Thrives in warm (24-30°C), wet conditions. Overwinters in twig cankers.",
        "immediate_actions": [
            "Remove and destroy infected plant parts immediately",
            "Avoid working in orchard when foliage is wet",
            "Apply copper-based bactericide at first symptoms"
        ],
        "treatment": [
            "Apply copper hydroxide 77% WP at 3 g/L",
            "Use copper sulfate + lime (Bordeaux mixture 1%)",
            "Spray oxytetracycline antibiotics if approved in your region",
            "Apply at 7-10 day intervals during wet weather",
            "Tank-mix copper with mancozeb for better control"
        ],
        "prevention": [
            "Plant resistant varieties (Candor, Contender, Redhaven)",
            "Maintain proper tree spacing (5-6 meters)",
            "Apply copper sprays in fall after leaf drop",
            "Spray copper before bud swell in spring",
            "Avoid excessive nitrogen fertilization",
            "Prune to improve air circulation",
            "Remove water sprouts and suckers regularly"
        ],
        "organic_solutions": [
            "Copper-based products (copper hydroxide, copper sulfate)",
            "Bordeaux mixture applications",
            "Plant resistant cultivars as primary control",
            "Biological control with beneficial bacteria (limited effectiveness)"
        ],
        "when_to_treat": "Begin at petal fall; continue every 10-14 days during wet weather",
        "weather_conditions": "High risk during warm, rainy periods (24-30°C with rain)"
    },
    
    "Peach___healthy": {
        "plant": "Peach",
        "disease": "Healthy Plant",
        "severity": "None",
        "symptoms": "Vibrant green leaves, healthy fruit development. Strong branch structure. No leaf spots or fruit blemishes.",
        "care_tips": [
            "Water deeply 40-50 L per tree weekly during growing season",
            "Apply NPK 10:10:10 fertilizer in early spring (1-2 kg per tree)",
            "Prune in late winter to maintain open center shape",
            "Thin fruits to 15-20 cm apart for better size and quality",
            "Apply dormant oil spray in winter for pest control",
            "Monitor regularly for pests and diseases"
        ],
        "seasonal_care": {
            "Spring": "Fertilize, apply fungicides, thin fruits after fruit set",
            "Summer": "Regular watering, harvest ripe fruits, pest monitoring",
            "Fall": "Reduce watering, clean up fallen fruits and leaves",
            "Winter": "Dormant pruning, dormant spray, protect from frost"
        }
    },
    
    # ========== PEPPER BELL DISEASES (2 classes) ==========
    "Pepperbell___Bacterial_spot": {
        "plant": "Pepper (Bell Pepper)",
        "disease": "Bacterial Spot",
        "severity": "High",
        "pathogen": "Xanthomonas campestris pv. vesicatoria (Bacteria)",
        "symptoms": "Small, dark brown to black spots on leaves with yellow halos. Leaf spots may coalesce causing leaf drop. Fruit shows raised, brown, corky spots. Severe defoliation reduces yield.",
        "causes": "Bacterial disease spread by splashing water, wind, and contaminated tools. Enters through stomata and wounds. Favored by warm (25-30°C), humid conditions. Survives in crop debris and on seeds.",
        "immediate_actions": [
            "Remove heavily infected plants from field",
            "Stop overhead irrigation immediately",
            "Apply copper-based bactericide",
            "Disinfect tools with 10% bleach solution"
        ],
        "treatment": [
            "Spray copper hydroxide 77% WP at 3 g/L",
            "Apply Bordeaux mixture (1%) every 7-10 days",
            "Use Streptomycin sulfate if legally available",
            "Tank-mix copper with mancozeb for fungal diseases",
            "Apply early morning when foliage is dry"
        ],
        "prevention": [
            "Use certified disease-free seeds and transplants",
            "Plant resistant varieties if available",
            "Practice 2-3 year crop rotation with non-solanaceous crops",
            "Space plants 45-60 cm apart for air circulation",
            "Use drip irrigation instead of overhead watering",
            "Remove and destroy crop residue after harvest",
            "Avoid working in wet fields",
            "Disinfect tools and equipment regularly"
        ],
        "organic_solutions": [
            "Copper-based fungicides (3 g/L)",
            "Biological control with Bacillus subtilis",
            "Neem oil (5 ml/L) as preventive",
            "Plant resistant varieties",
            "Crop rotation and sanitation"
        ],
        "when_to_treat": "Begin preventive sprays at transplanting; repeat every 7-10 days",
        "weather_conditions": "High risk during warm, humid weather with frequent rain"
    },
    
    "Pepperbell___healthy": {
        "plant": "Pepper (Bell Pepper)",
        "disease": "Healthy Plant",
        "severity": "None",
        "symptoms": "Dark green foliage, vigorous growth. Healthy fruit development. No leaf spots or discoloration.",
        "care_tips": [
            "Maintain soil pH 6.0-6.8 for optimal growth",
            "Water consistently (25-30 mm per week)",
            "Apply balanced fertilizer NPK 5:10:10 every 2 weeks",
            "Mulch around plants to retain moisture",
            "Stake plants to support heavy fruit load",
            "Monitor for aphids, thrips, and other pests"
        ],
        "fertilization": {
            "At_planting": "Compost or well-rotted manure (2-3 kg per plant)",
            "Vegetative_stage": "NPK 19:19:19 at 2 g/L every 2 weeks",
            "Flowering_fruiting": "NPK 13:0:45 at 2 g/L for fruit development"
        }
    },
    
    # ========== POTATO DISEASES (3 classes) ==========
    "Potato___Early_blight": {
        "plant": "Potato",
        "disease": "Early Blight",
        "severity": "Moderate to High",
        "pathogen": "Alternaria solani (Fungus)",
        "symptoms": "Dark brown spots with concentric rings (target pattern) on older leaves. Lesions have yellow halo. Stems may show dark lesions. Leaves yellow and drop prematurely.",
        "causes": "Fungal disease favored by warm (24-29°C), humid conditions with leaf wetness. Spreads by wind and water splash. Overwinters in crop debris and soil. Stressed plants more susceptible.",
        "immediate_actions": [
            "Remove infected lower leaves",
            "Apply fungicide at first symptoms",
            "Improve air circulation",
            "Ensure adequate plant nutrition"
        ],
        "treatment": [
            "Apply Chlorothalonil 75% WP at 2 g/L every 7-10 days",
            "Use Mancozeb 75% WP at 2.5 g/L",
            "Spray Azoxystrobin 23% SC at 1 ml/L",
            "Alternate fungicide modes of action",
            "Begin treatment when conditions favor disease"
        ],
        "prevention": [
            "Plant certified disease-free seed potatoes",
            "Practice 2-3 year crop rotation",
            "Hill soil around plants to protect tubers",
            "Maintain adequate plant spacing (30 cm in row)",
            "Apply balanced fertilizer, avoid nitrogen excess",
            "Remove volunteer potatoes from previous crop",
            "Destroy crop residue after harvest"
        ],
        "organic_solutions": [
            "Copper fungicides (3 g/L)",
            "Baking soda spray (5 g/L + 1 ml liquid soap)",
            "Neem oil (5 ml/L) as preventive",
            "Bordeaux mixture (1%)",
            "Bacillus subtilis biological fungicide"
        ],
        "when_to_treat": "Start when plants are 15-20 cm tall or at first symptoms",
        "weather_conditions": "Active in warm days (24-29°C) with humid nights and dew"
    },
    
    "Potato___Late_blight": {
        "plant": "Potato",
        "disease": "Late Blight",
        "severity": "Very High - Epidemic Potential",
        "pathogen": "Phytophthora infestans (Oomycete)",
        "symptoms": "Water-soaked lesions on leaves that turn brown-black. White fuzzy mold on undersides in humid conditions. Dark lesions on stems. Tubers show brown, granular rot. Can destroy entire crop in days.",
        "causes": "Oomycete (water mold) that spreads explosively in cool (10-25°C), wet weather. Requires 4-6 hours leaf wetness. Spreads by wind-borne sporangia. Can travel kilometers. Same pathogen as Irish potato famine.",
        "immediate_actions": [
            "URGENT: Remove and destroy infected plants immediately",
            "Apply fungicide to all plants same day",
            "Stop irrigation completely",
            "Hill up soil to protect tubers",
            "Alert neighboring farmers"
        ],
        "treatment": [
            "Apply Metalaxyl + Mancozeb at 2.5 g/L immediately",
            "Use Cymoxanil + Famoxadone as directed",
            "Spray Copper hydroxide 77% WP at 3 g/L",
            "Apply every 5-7 days during favorable weather",
            "Alternate chemistry to prevent resistance",
            "Continue 14 days after last symptoms"
        ],
        "prevention": [
            "Plant resistant varieties (Defender, Sarpo Mira, Cara)",
            "Use certified disease-free seed potatoes only",
            "Apply preventive fungicides before disease appears",
            "Monitor weather forecasts - treat before rain",
            "Hill plants to 15-20 cm to protect tubers",
            "Space rows 75-90 cm apart",
            "Remove volunteer potatoes and tomatoes (alternate host)",
            "Destroy cull piles immediately",
            "Harvest in dry weather"
        ],
        "organic_solutions": [
            "Copper-based fungicides (3 g/L) - apply preventively",
            "Bordeaux mixture (1%) every 5-7 days",
            "Plant highly resistant varieties (most important)",
            "Remove lower leaves to reduce humidity",
            "No effective organic cure once established"
        ],
        "when_to_treat": "Preventively when forecast shows cool, wet weather; CRITICAL in epidemic areas",
        "weather_conditions": "CRITICAL ALERT: Cool nights (10-20°C) with rain, fog, or heavy dew",
        "additional_notes": "Most destructive potato disease worldwide. Coordinate with neighbors for area-wide control. Can cause 100% crop loss in 7-10 days."
    },
    
    "Potato___healthy": {
        "plant": "Potato",
        "disease": "Healthy Plant",
        "severity": "None",
        "symptoms": "Dark green foliage, vigorous growth. Strong stems. Normal tuber development underground.",
        "care_tips": [
            "Plant certified seed potatoes in well-drained soil",
            "Hill plants when 15-20 cm tall to protect tubers from sunlight",
            "Water regularly (25-30 mm per week), more during tuber formation",
            "Apply fertilizer: NPK 5:10:10 at planting, side-dress with nitrogen at hilling",
            "Monitor for Colorado potato beetles and aphids",
            "Harvest when tops die back naturally"
        ],
        "fertilization": {
            "At_planting": "NPK 5:10:10 at 400 kg/ha or compost 10 tons/ha",
            "At_hilling": "Urea 100 kg/ha or ammonium sulfate 150 kg/ha",
            "Additional": "Foliar spray of potassium during tuber bulking"
        }
    },
    
    # ========== TOMATO DISEASES (8 classes) ==========
    "Tomato___Bacterial_spot": {
        "plant": "Tomato",
        "disease": "Bacterial Spot",
        "severity": "High",
        "pathogen": "Xanthomonas species (Bacteria)",
        "symptoms": "Small, dark brown to black spots on leaves with yellow halos. Spots may have greasy appearance. Fruit shows small, raised brown spots with white halo. Severe defoliation.",
        "causes": "Bacterial disease spread by water splash, wind, and contaminated tools. Enters through stomata and wounds. Thrives in warm (25-30°C), humid weather. Survives on seeds and crop debris.",
        "immediate_actions": [
            "Remove severely infected plants",
            "Stop overhead watering immediately",
            "Apply copper-based spray",
            "Improve air circulation"
        ],
        "treatment": [
            "Spray copper hydroxide 77% WP at 3 g/L",
            "Apply Bordeaux mixture (1%) every 7 days",
            "Use copper + mancozeb tank mix",
            "Acibenzolar-S-methyl for systemic acquired resistance",
            "Treat early morning when foliage is dry"
        ],
        "prevention": [
            "Use certified disease-free seeds and transplants",
            "Practice 2-3 year crop rotation with non-solanaceous crops",
            "Space plants 60 cm apart for air circulation",
            "Use drip irrigation, avoid overhead watering",
            "Apply copper sprays preventively",
            "Remove and destroy infected plants",
            "Disinfect tools with 10% bleach solution",
            "Mulch to prevent soil splash"
        ],
        "organic_solutions": [
            "Copper-based fungicides (3 g/L)",
            "Bordeaux mixture applications",
            "Biological control with Bacillus subtilis",
            "Neem oil (5 ml/L) as preventive",
            "Plant resistant varieties"
        ],
        "when_to_treat": "Begin preventive sprays at transplanting; repeat every 7-10 days",
        "weather_conditions": "High risk during warm, humid weather with frequent rain or heavy dew"
    },
    
    "Tomato___Early_blight": {
        "plant": "Tomato",
        "disease": "Early Blight",
        "severity": "Moderate to High",
        "pathogen": "Alternaria solani (Fungus)",
        "symptoms": "Dark brown spots with concentric rings (target pattern) on older leaves. Yellow halo around spots. Stem lesions near soil line. Leaves yellow and drop from bottom up.",
        "causes": "Fungal disease favored by warm (24-29°C), humid conditions. Spreads by wind and water splash. Overwinters in crop debris. Most severe on stressed or nutrient-deficient plants.",
        "immediate_actions": [
            "Remove infected lower leaves",
            "Mulch around plants to prevent soil splash",
            "Apply fungicide at first symptoms",
            "Ensure adequate plant nutrition"
        ],
        "treatment": [
            "Apply Chlorothalonil 75% WP at 2 g/L every 7-10 days",
            "Use Mancozeb 75% WP at 2.5 g/L",
            "Spray Azoxystrobin 23% SC at 1 ml/L for systemic control",
            "Alternate fungicide modes of action to prevent resistance",
            "Continue treatment throughout season"
        ],
        "prevention": [
            "Practice crop rotation (3 years away from tomatoes/potatoes)",
            "Space plants 60-75 cm apart",
            "Stake or cage plants to keep foliage off ground",
            "Mulch with straw or plastic to prevent soil splash",
            "Water at base of plants in morning only",
            "Maintain adequate nitrogen and potassium levels",
            "Remove lower leaves as plants grow",
            "Clean up and destroy crop debris after harvest"
        ],
        "organic_solutions": [
            "Copper fungicides (3 g/L) as preventive",
            "Baking soda spray (5 g/L + 1 ml liquid soap per liter)",
            "Neem oil (5 ml/L) every 7-14 days",
            "Bacillus subtilis biological fungicide",
            "Compost tea applications"
        ],
        "when_to_treat": "Start when plants are 20-30 cm tall or at first symptoms",
        "weather_conditions": "Active in warm days (24-29°C) with humid nights, heavy dew, or fog"
    },
    
    "Tomato___Late_blight": {
        "plant": "Tomato",
        "disease": "Late Blight",
        "severity": "Very High - Epidemic Potential",
        "pathogen": "Phytophthora infestans (Oomycete)",
        "symptoms": "Water-soaked spots on leaves that rapidly enlarge. White fuzzy growth on undersides during humid conditions. Dark, greasy-appearing lesions on stems. Firm, brown fruit rot with greasy appearance.",
        "causes": "Oomycete pathogen (water mold) that spreads rapidly in cool (10-25°C), wet weather. Requires 6-12 hours of leaf wetness. Can destroy entire crop in 7-10 days. Spreads by wind-borne sporangia.",
        "immediate_actions": [
            "URGENT: Remove and destroy infected plants immediately - do not compost",
            "Apply fungicide to healthy plants same day",
            "Improve air circulation and reduce humidity",
            "Stop overhead watering completely",
            "Alert neighboring farmers"
        ],
        "treatment": [
            "Apply Metalaxyl + Mancozeb at 2.5 g/L immediately",
            "Use Cymoxanil + Famoxadone at recommended rate",
            "Spray Copper hydroxide 77% WP at 3 g/L",
            "Apply every 5-7 days during disease-favorable weather",
            "Alternate modes of action to prevent resistance",
            "Continue 2 weeks after symptoms cease"
        ],
        "prevention": [
            "Plant late blight resistant varieties (Mountain Merit, Defiant PHR, Iron Lady)",
            "Use certified disease-free transplants only",
            "Space plants 60-90 cm apart for air circulation",
            "Stake and prune to keep foliage off ground",
            "Water at base of plants in morning only",
            "Apply preventive fungicides before rain events",
            "Monitor weather forecasts - treat before rain",
            "Remove volunteer tomatoes and potatoes (alternate host)",
            "Destroy crop residues after harvest",
            "Use plastic mulch to reduce soil splash"
        ],
        "organic_solutions": [
            "Copper-based fungicides (3 g/L) - apply before infection",
            "Bordeaux mixture (1%) every 7 days preventively",
            "Actinovate (Streptomyces lydicus) as preventive",
            "Plant resistant varieties as primary control",
            "Remove lower leaves to improve air flow",
            "No effective organic cure once established"
        ],
        "when_to_treat": "Preventively when weather forecast shows conditions favorable for disease",
        "weather_conditions": "CRITICAL ALERT: Cool nights (10-20°C) with rain, fog, or heavy dew",
        "additional_notes": "This is the most destructive tomato disease. Can kill plants within a week. Related to Irish potato famine pathogen. Coordinate with neighbors for area-wide control."
    },
    
    "Tomato___Leaf_Mold": {
        "plant": "Tomato",
        "disease": "Leaf Mold",
        "severity": "Moderate",
        "pathogen": "Passalora fulva (Fungus)",
        "symptoms": "Yellow spots on upper leaf surface. Olive-green to brown velvety mold on lower leaf surface. Older leaves affected first. Severe infection causes leaf drop and reduced yield.",
        "causes": "Fungal disease common in greenhouse and high tunnel production. Requires high humidity (above 85%) and moderate temperatures (20-25°C). Spores spread by air movement and water splash.",
        "immediate_actions": [
            "Increase ventilation to reduce humidity",
            "Remove infected leaves",
            "Reduce plant density if possible",
            "Apply fungicide if severe"
        ],
        "treatment": [
            "Apply Chlorothalonil 75% WP at 2 g/L",
            "Use Mancozeb 75% WP at 2.5 g/L",
            "Spray Copper fungicides at 3 g/L",
            "Apply every 7-14 days as needed",
            "Treat early morning to allow foliage to dry"
        ],
        "prevention": [
            "Plant resistant varieties (many F1 hybrids have resistance)",
            "Maintain humidity below 85% in greenhouses",
            "Ensure proper spacing (60-75 cm) for air circulation",
            "Provide adequate ventilation in protected structures",
            "Avoid overhead watering",
            "Remove lower leaves to improve air flow",
            "Sanitize greenhouse between crops"
        ],
        "organic_solutions": [
            "Sulfur-based fungicides (3 g/L)",
            "Increase air circulation and reduce humidity",
            "Biological fungicides (Bacillus subtilis)",
            "Milk spray (1 part milk to 9 parts water)",
            "Potassium bicarbonate (5 g/L)"
        ],
        "when_to_treat": "When humidity consistently above 85% or at first symptoms",
        "weather_conditions": "Most problematic in greenhouses with poor ventilation and high humidity"
    },
    
    "Tomato___Septoria_leaf_spot": {
        "plant": "Tomato",
        "disease": "Septoria Leaf Spot",
        "severity": "Moderate to High",
        "pathogen": "Septoria lycopersici (Fungus)",
        "symptoms": "Small, circular spots with dark borders and gray centers on leaves. Black specks (pycnidia) visible in center of spots. Lower leaves affected first. Severe defoliation possible.",
        "causes": "Fungal disease spread by water splash and tools. Requires moisture and moderate temperatures (15-27°C). Overwinters in crop debris and on weeds. Most active during rainy periods.",
        "immediate_actions": [
            "Remove infected lower leaves",
            "Mulch to prevent soil splash",
            "Apply fungicide at first symptoms",
            "Stop overhead irrigation"
        ],
        "treatment": [
            "Apply Chlorothalonil 75% WP at 2 g/L every 7-10 days",
            "Use Mancozeb 75% WP at 2.5 g/L",
            "Spray Copper fungicides at 3 g/L",
            "Continue treatment throughout season",
            "Treat before rain events for best control"
        ],
        "prevention": [
            "Practice 2-3 year crop rotation",
            "Use disease-free transplants",
            "Space plants 60-75 cm apart",
            "Stake plants to keep foliage off ground",
            "Mulch with straw or plastic",
            "Water at soil level in morning",
            "Remove lower leaves as plants grow",
            "Control weeds that may harbor pathogen",
            "Clean up crop debris after harvest"
        ],
        "organic_solutions": [
            "Copper fungicides (3 g/L)",
            "Neem oil spray (5 ml/L)",
            "Compost tea applications",
            "Baking soda + liquid soap spray",
            "Bacillus subtilis products"
        ],
        "when_to_treat": "Begin when plants flower or at first symptoms",
        "weather_conditions": "Most active during warm, rainy periods (15-27°C with frequent rain)"
    },
    
    "Tomato___Spider_mites_Two_spotted_spider_mite": {
        "plant": "Tomato",
        "disease": "Two-Spotted Spider Mite Infestation",
        "severity": "Moderate to High",
        "pathogen": "Tetranychus urticae (Arachnid Pest)",
        "symptoms": "Yellow stippling on leaves (tiny yellow dots). Fine webbing on undersides of leaves. Leaves become bronzed, dry, and drop. Reduced plant vigor and yield. Mites visible as tiny moving dots.",
        "causes": "Pest infestation, not a disease. Spider mites thrive in hot (27-32°C), dry conditions. Populations explode rapidly (generation in 7-14 days). Common in drought-stressed plants and greenhouses.",
        "immediate_actions": [
            "Spray plants forcefully with water to dislodge mites",
            "Increase humidity if in greenhouse",
            "Apply miticide or insecticidal soap",
            "Release predatory mites if available"
        ],
        "treatment": [
            "Spray insecticidal soap or horticultural oil",
            "Apply Abamectin miticide as directed",
            "Use Spiromesifen for eggs and immature stages",
            "Spray undersides of leaves thoroughly",
            "Repeat applications every 5-7 days",
            "Rotate chemical classes to prevent resistance"
        ],
        "prevention": [
            "Maintain adequate soil moisture to reduce plant stress",
            "Avoid excessive nitrogen fertilization",
            "Monitor plants regularly (check undersides of leaves)",
            "Encourage beneficial insects (ladybugs, lacewings)",
            "Use reflective mulches to deter mites",
            "Remove heavily infested plants",
            "Clean up weeds that may harbor mites"
        ],
        "organic_solutions": [
            "Neem oil spray (5 ml/L) - apply to undersides of leaves",
            "Insecticidal soap applications",
            "Horticultural oil sprays",
            "Predatory mites (Phytoseiulus persimilis) release",
            "Strong water spray to dislodge mites",
            "Garlic or pepper spray",
            "Increase humidity in protected cultivation"
        ],
        "when_to_treat": "At first signs of stippling or when mites detected",
        "weather_conditions": "Most problematic in hot, dry weather (27-32°C with low humidity)"
    },
    
    "Tomato___Target_Spot": {
        "plant": "Tomato",
        "disease": "Target Spot",
        "severity": "Moderate to High",
        "pathogen": "Corynespora cassiicola (Fungus)",
        "symptoms": "Brown spots with concentric rings on leaves (target pattern). Spots on stems and fruits. Lesions may have yellow halo. Severe infection causes defoliation and fruit drop.",
        "causes": "Fungal disease favored by warm (20-30°C), humid conditions with long leaf wetness periods. Spreads by wind and rain splash. More severe in tropical and subtropical regions.",
        "immediate_actions": [
            "Remove infected plant parts",
            "Apply fungicide at first symptoms",
            "Improve air circulation",
            "Reduce leaf wetness duration"
        ],
        "treatment": [
            "Apply Azoxystrobin 23% SC at 1 ml/L",
            "Use Chlorothalonil 75% WP at 2 g/L",
            "Spray Mancozeb 75% WP at 2.5 g/L",
            "Apply every 7-14 days depending on disease pressure",
            "Alternate fungicide modes of action"
        ],
        "prevention": [
            "Plant resistant or tolerant varieties",
            "Practice crop rotation (2-3 years)",
            "Space plants adequately (60-75 cm)",
            "Stake plants for air circulation",
            "Avoid overhead irrigation",
            "Mulch to prevent soil splash",
            "Remove lower leaves progressively",
            "Clean up crop debris after harvest"
        ],
        "organic_solutions": [
            "Copper-based fungicides (3 g/L)",
            "Biological fungicides (Bacillus subtilis)",
            "Neem oil (5 ml/L)",
            "Improve cultural practices for disease reduction"
        ],
        "when_to_treat": "Begin protective sprays at flowering or at first symptoms",
        "weather_conditions": "Most severe in warm, humid conditions (20-30°C) with frequent rain"
    },
    
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "plant": "Tomato",
        "disease": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "severity": "Very High",
        "pathogen": "Begomovirus (Virus transmitted by whiteflies)",
        "symptoms": "Upward curling and yellowing of leaves. Reduced leaf size and interveinal chlorosis. Stunted plant growth. Flowers drop, little to no fruit set. Severe yield loss.",
        "causes": "Viral disease transmitted by whiteflies (Bemisia tabaci). Cannot be cured once infected. Whiteflies acquire virus while feeding on infected plants. Virus does not spread mechanically.",
        "immediate_actions": [
            "Remove and destroy infected plants immediately",
            "Control whitefly populations urgently",
            "Use yellow sticky traps for whiteflies",
            "Apply insecticides for whitefly control"
        ],
        "treatment": [
            "NO CURE for virus - focus on whitefly control",
            "Remove infected plants to reduce virus source",
            "Spray imidacloprid or thiamethoxam for whiteflies",
            "Use insecticidal soap or horticultural oil",
            "Apply neem oil (systemic effect on whiteflies)",
            "Install insect-proof screens in greenhouses"
        ],
        "prevention": [
            "Plant resistant varieties (TY varieties with resistance genes)",
            "Use virus-free transplants from certified nurseries",
            "Install reflective silver mulches to repel whiteflies",
            "Use insect-proof netting (50-mesh) in nurseries and greenhouses",
            "Control whiteflies from seedling stage",
            "Remove and destroy infected plants immediately",
            "Eliminate weeds that host whiteflies",
            "Avoid planting near infected fields",
            "Use trap crops (cotton, hibiscus) around tomato fields"
        ],
        "organic_solutions": [
            "Yellow sticky traps for whitefly monitoring and mass trapping",
            "Neem oil (5 ml/L) for whitefly control - apply weekly",
            "Insecticidal soap sprays",
            "Release beneficial insects (Encarsia formosa, Eretmocerus eremicus)",
            "Reflective mulches to deter whiteflies",
            "Plant resistant varieties (most important)",
            "Barrier crops and physical exclusion"
        ],
        "when_to_treat": "Prevention critical - control whiteflies before planting and continuously",
        "weather_conditions": "Whiteflies thrive in warm, dry weather (25-32°C)",
        "additional_notes": "Major disease in tropical and subtropical regions. Prevention through resistant varieties and whitefly control is essential. Once infected, plants must be removed."
    },
    
    "Tomato___Tomato_mosaic_virus": {
        "plant": "Tomato",
        "disease": "Tomato Mosaic Virus (ToMV)",
        "severity": "High",
        "pathogen": "Tobamovirus (Virus)",
        "symptoms": "Mottled light and dark green pattern on leaves (mosaic). Distorted, narrow leaves (fern leaf). Stunted growth. Fruit may show uneven ripening and brown streaks internally.",
        "causes": "Highly contagious virus spread by mechanical contact (hands, tools, clothing). Survives in crop debris and on greenhouse structures. Also seed-borne. Very stable virus - can persist for years.",
        "immediate_actions": [
            "Remove and destroy infected plants immediately",
            "Wash hands with soap and water",
            "Disinfect all tools and surfaces",
            "Avoid tobacco use near plants (tobacco carries related virus)"
        ],
        "treatment": [
            "NO CHEMICAL TREATMENT available",
            "Remove infected plants promptly",
            "Disinfect tools with 10% bleach solution or trisodium phosphate",
            "Spray milk solution (1:9 milk:water) on hands before handling plants",
            "Plant resistant varieties for future crops"
        ],
        "prevention": [
            "Use certified virus-free seeds and transplants",
            "Plant resistant varieties (ToMV resistance genes Tm-1, Tm-2)",
            "Wash hands thoroughly with soap before handling plants",
            "Disinfect tools, stakes, and equipment regularly",
            "Avoid tobacco use near tomato plants",
            "Remove and destroy infected plants immediately",
            "Clean greenhouse structures with disinfectant between crops",
            "Control aphids which may spread virus",
            "Use new soil or sterilize soil for transplants"
        ],
        "organic_solutions": [
            "Prevention is only control - no cure available",
            "Plant resistant varieties",
            "Strict sanitation practices",
            "Milk spray on hands (20% milk solution) before handling",
            "Remove infected plants promptly",
            "Control aphid vectors with neem oil"
        ],
        "when_to_treat": "Prevention only - no treatment once infected",
        "weather_conditions": "Can occur in any weather - spread by contact, not environmental conditions",
        "additional_notes": "Very stable virus. Can survive for years in dried plant tissue. Smokers should avoid handling plants. Different from tobacco mosaic virus but closely related."
    },
    
    "Tomato___healthy": {
        "plant": "Tomato",
        "disease": "Healthy Plant",
        "severity": "None",
        "symptoms": "Dark green foliage, vigorous growth. Abundant flowers and fruit set. No leaf spots, discoloration, or deformities.",
        "care_tips": [
            "Water consistently (25-30 mm per week), more during fruiting",
            "Fertilize regularly: NPK 5:10:10 every 2 weeks",
            "Stake or cage indeterminate varieties for support",
            "Prune suckers on indeterminate types for larger fruits",
            "Mulch around plants to conserve moisture and prevent soil splash",
            "Monitor regularly for pests (hornworms, aphids, whiteflies) and diseases"
        ],
        "fertilization": {
            "At_transplanting": "Starter fertilizer (10-52-10) or compost in planting hole",
            "Vegetative_stage": "NPK 20:20:20 at 2 g/L every 2 weeks",
            "Flowering_fruiting": "NPK 15:5:30 for fruit development, plus calcium for blossom end rot prevention",
            "Foliar": "Calcium nitrate spray every 2 weeks to prevent disorders"
        },
        "seasonal_care": {
            "Early_season": "Transplant after frost, mulch, stake plants, apply starter fertilizer",
            "Mid_season": "Regular watering, side-dress with nitrogen, remove suckers, monitor pests",
            "Late_season": "Reduce watering, harvest ripe fruits regularly, remove diseased leaves",
            "Post_harvest": "Remove plants, clean up debris, rotate crop location next year"
        }
    }
}

def get_disease_info(class_name):
    """
    Get comprehensive disease information for a given class
    
    Args:
        class_name: Plant disease class name (e.g., "Tomato___Late_blight")
    
    Returns:
        Dictionary with complete disease information
    """
    return DISEASE_DATABASE.get(class_name, {
        "plant": "Unknown",
        "disease": "Information Not Available",
        "severity": "Unknown",
        "symptoms": "No information available for this plant-disease combination. Please consult local agricultural extension service.",
        "causes": "Unknown",
        "immediate_actions": ["Consult agricultural expert for proper diagnosis"],
        "treatment": ["Seek professional agricultural advice"],
        "prevention": ["Follow general good agricultural practices"],
        "organic_solutions": ["Consult organic farming expert"],
        "care_tips": ["Maintain proper plant nutrition and watering"]
    })

def format_disease_severity(severity):
    """
    Format severity level with appropriate emoji indicator
    
    Args:
        severity: Severity level string
    
    Returns:
        Emoji representing severity
    """
    severity_map = {
        "None": "✅",
        "Low": "🟢",
        "Low to Moderate": "🟡",
        "Moderate": "🟡",
        "Moderate to High": "🟠",
        "High": "🔴",
        "Very High": "🔴⚠️",
        "Very High - Epidemic Potential": "🔴⚠️⚠️",
        "Unknown": "❓"
    }
    return severity_map.get(severity, "❓")

def get_all_plants():
    """Get list of all plants in database"""
    plants = set()
    for disease_class, info in DISEASE_DATABASE.items():
        plants.add(info['plant'])
    return sorted(list(plants))

def get_diseases_by_plant(plant_name):
    """
    Get all diseases for a specific plant
    
    Args:
        plant_name: Name of the plant
    
    Returns:
        List of disease information dictionaries
    """
    diseases = []
    for disease_class, info in DISEASE_DATABASE.items():
        if info['plant'] == plant_name:
            diseases.append({
                'class': disease_class,
                'disease': info['disease'],
                'severity': info['severity'],
                'info': info
            })
    return diseases

def get_database_stats():
    """Get statistics about the disease database"""
    total_diseases = len(DISEASE_DATABASE)
    plants = get_all_plants()
    healthy_count = sum(1 for k in DISEASE_DATABASE.keys() if 'healthy' in k.lower())
    disease_count = total_diseases - healthy_count
    
    return {
        'total_entries': total_diseases,
        'total_plants': len(plants),
        'disease_entries': disease_count,
        'healthy_entries': healthy_count,
        'plants': plants
    }

# Example usage
if __name__ == "__main__":
    print("="*60)
    print("🌱 FARMCARE DISEASE DATABASE")
    print("="*60)
    
    stats = get_database_stats()
    print(f"\n📊 Database Statistics:")
    print(f"   Total Entries: {stats['total_entries']}")
    print(f"   Plants Covered: {stats['total_plants']}")
    print(f"   Disease Entries: {stats['disease_entries']}")
    print(f"   Healthy Plant Entries: {stats['healthy_entries']}")
    
    print(f"\n🌿 Plants in Database:")
    for i, plant in enumerate(stats['plants'], 1):
        print(f"   {i}. {plant}")
    
    print("\n" + "="*60)
    print("✓ Complete disease database loaded!")
    print("="*60)