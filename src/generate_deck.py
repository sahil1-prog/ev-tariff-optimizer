import collections
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_presentation():
    prs = Presentation()
    
    # Set slide dimensions to 16:9 widescreen
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Colors
    bg_dark = RGBColor(6, 11, 19)        # #060b13
    primary_color = RGBColor(16, 185, 129)  # #10b981 (Mint Green)
    secondary_color = RGBColor(59, 130, 246) # #3b82f6 (Electric Blue)
    accent_color = RGBColor(139, 92, 246)   # #8b5cf6 (Purple)
    text_light = RGBColor(248, 250, 252)     # #f8fafc
    text_muted = RGBColor(148, 163, 184)     # #94a3b8
    danger_color = RGBColor(239, 68, 68)     # #ef4444
    success_color = RGBColor(16, 185, 129)   # #10b981
    
    # Helper to set slide background
    def set_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = bg_dark
        
    # Helper to add a slide title
    def add_slide_header(slide, title_text, category_text="EV TARIFF OPTIMIZATION"):
        # Category/Tracker
        txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
        tf = txBox.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = category_text.upper()
        p.font.name = 'Outfit'
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = primary_color
        
        # Main Title
        txBox2 = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.7), Inches(0.8))
        tf2 = txBox2.text_frame
        tf2.word_wrap = True
        tf2.margin_left = tf2.margin_right = tf2.margin_top = tf2.margin_bottom = 0
        p2 = tf2.paragraphs[0]
        p2.text = title_text
        p2.font.name = 'Outfit'
        p2.font.size = Pt(28)
        p2.font.bold = True
        p2.font.color.rgb = text_light

    # Helper to add bullet lists
    def add_bullets(tf, bullets, font_size=13, space_after=12):
        for idx, bullet in enumerate(bullets):
            p = tf.paragraphs[0] if idx == 0 and tf.paragraphs[0].text == "" else tf.add_paragraph()
            p.text = "• " + bullet
            p.font.name = 'Inter'
            p.font.size = Pt(font_size)
            p.font.color.rgb = text_light
            p.space_after = Pt(space_after)

    slide_layout = prs.slide_layouts[6] # Blank slide

    # ==========================================
    # SLIDE 1: Title Slide (Cover)
    # ==========================================
    slide1 = prs.slides.add_slide(slide_layout)
    set_background(slide1)
    
    # Main Title & Subtitle Box
    txBox = slide1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.3), Inches(2.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    
    p_title = tf.paragraphs[0]
    p_title.text = "Agentic AI-Based Dynamic Tariff Optimization"
    p_title.font.name = 'Outfit'
    p_title.font.size = Pt(40)
    p_title.font.bold = True
    p_title.font.color.rgb = primary_color
    p_title.space_after = Pt(12)
    
    p_sub = tf.add_paragraph()
    p_sub.text = "For EV Charging Networks Using Large-Scale Charging Session Data"
    p_sub.font.name = 'Outfit'
    p_sub.font.size = Pt(20)
    p_sub.font.color.rgb = text_light
    
    # Submitter Details
    authorBox = slide1.shapes.add_textbox(Inches(1.0), Inches(4.8), Inches(11.3), Inches(1.8))
    tf_author = authorBox.text_frame
    tf_author.word_wrap = True
    tf_author.margin_left = tf_author.margin_right = tf_author.margin_top = tf_author.margin_bottom = 0
    
    p_org = tf_author.paragraphs[0]
    p_org.text = "Open Project 2026 Submission by Society of Business"
    p_org.font.name = 'Inter'
    p_org.font.size = Pt(14)
    p_org.font.italic = True
    p_org.font.color.rgb = text_muted
    p_org.space_after = Pt(8)
    
    p_author = tf_author.add_paragraph()
    p_author.text = "Submitted by: Sahil (Enrollment: 23115127)"
    p_author.font.name = 'Inter'
    p_author.font.size = Pt(15)
    p_author.font.bold = True
    p_author.font.color.rgb = primary_color

    # ==========================================
    # SLIDE 2: The Charging Dilemma & Scope
    # ==========================================
    slide2 = prs.slides.add_slide(slide_layout)
    set_background(slide2)
    add_slide_header(slide2, "The Charging Dilemma & Project Scope", "1. THE CHARGING DILEMMA")
    
    # Left Column (Core Bullets)
    leftBox2 = slide2.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_left2 = leftBox2.text_frame
    tf_left2.word_wrap = True
    tf_left2.margin_left = tf_left2.margin_right = tf_left2.margin_top = tf_left2.margin_bottom = 0
    
    p_lh2 = tf_left2.paragraphs[0]
    p_lh2.text = "Strategic Core Dilemmas"
    p_lh2.font.name = 'Outfit'
    p_lh2.font.size = Pt(20)
    p_lh2.font.bold = True
    p_lh2.font.color.rgb = secondary_color
    p_lh2.space_after = Pt(14)
    
    bullets2 = [
        "Grid Transformer Stability: Localized charger grid demand spikes overload transformers during business and commute peak intervals.",
        "Adaptive System Goal: Autonomously predict charger occupancies and compute dynamic price signals to regulate charging demands.",
        "Large-Scale Datasets: Structured and optimized on Caltech ACN workplace logs (30k+ sessions) and public Shenzhen grids (24.7k charging piles)."
    ]
    add_bullets(tf_left2, bullets2, font_size=13, space_after=12)
    
    # Right Column (Problem vs Solution comparison card text)
    rightBox2 = slide2.shapes.add_textbox(Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_right2 = rightBox2.text_frame
    tf_right2.word_wrap = True
    tf_right2.margin_left = tf_right2.margin_right = tf_right2.margin_top = tf_right2.margin_bottom = 0
    
    p_rh2_danger = tf_right2.paragraphs[0]
    p_rh2_danger.text = "✗ The Problem: Inflexible Flat Tariffs"
    p_rh2_danger.font.name = 'Outfit'
    p_rh2_danger.font.size = Pt(16)
    p_rh2_danger.font.bold = True
    p_rh2_danger.font.color.rgb = danger_color
    p_rh2_danger.space_after = Pt(6)
    
    p_rd2_danger = tf_right2.add_paragraph()
    p_rd2_danger.text = "Fixed ₹15.00/kWh rate offers zero incentive for users to schedule charging sessions off-peak. The outcome is severe congestion queues and grid strain."
    p_rd2_danger.font.name = 'Inter'
    p_rd2_danger.font.size = Pt(13)
    p_rd2_danger.font.color.rgb = text_muted
    p_rd2_danger.space_after = Pt(24)
    
    p_rh2_success = tf_right2.add_paragraph()
    p_rh2_success.text = "✓ The Solution: Agentic Dynamic Tariffs"
    p_rh2_success.font.name = 'Outfit'
    p_rh2_success.font.size = Pt(16)
    p_rh2_success.font.bold = True
    p_rh2_success.font.color.rgb = success_color
    p_rh2_success.space_after = Pt(6)
    
    p_rd2_success = tf_right2.add_paragraph()
    p_rd2_success.text = "AI surges tariffs (up to ₹25.00/kWh) when predicted station load exceeds 80%, and discounts rates (down to ₹10.00/kWh) during off-peak valleys (<30%)."
    p_rd2_success.font.name = 'Inter'
    p_rd2_success.font.size = Pt(13)
    p_rd2_success.font.color.rgb = text_light

    # ==========================================
    # SLIDE 3: Multi-Agent AI Framework
    # ==========================================
    slide3 = prs.slides.add_slide(slide_layout)
    set_background(slide3)
    add_slide_header(slide3, "Multi-Agent AI Architecture", "2. MULTI-AGENT FRAMEWORK")
    
    # 3 Columns for 3 Agents
    # Agent 1
    box_a1 = slide3.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.8))
    tf_a1 = box_a1.text_frame
    tf_a1.word_wrap = True
    p_a1_title = tf_a1.paragraphs[0]
    p_a1_title.text = "1. Demand Predictor"
    p_a1_title.font.name = 'Outfit'
    p_a1_title.font.size = Pt(18)
    p_a1_title.font.bold = True
    p_a1_title.font.color.rgb = primary_color
    p_a1_title.space_after = Pt(10)
    
    p_a1_desc = tf_a1.add_paragraph()
    p_a1_desc.text = "Forecasts charger occupancy and total charging kW load hourly. Integrates LightGBM regressors trained on historical lags and rolling averages. Translates values to sigmoid congestion probabilities."
    p_a1_desc.font.name = 'Inter'
    p_a1_desc.font.size = Pt(13)
    p_a1_desc.font.color.rgb = text_light
    p_a1_desc.space_after = Pt(16)
    
    p_a1_io = tf_a1.add_paragraph()
    p_a1_io.text = "• Inputs: Temporal, Lags, Rolling\n• Outputs: Occupancy forecaster values"
    p_a1_io.font.name = 'Fira Code'
    p_a1_io.font.size = Pt(11)
    p_a1_io.font.color.rgb = text_muted
    
    # Agent 2
    box_a2 = slide3.shapes.add_textbox(Inches(4.8), Inches(1.8), Inches(3.6), Inches(4.8))
    tf_a2 = box_a2.text_frame
    tf_a2.word_wrap = True
    p_a2_title = tf_a2.paragraphs[0]
    p_a2_title.text = "2. Tariff Pricing Agent"
    p_a2_title.font.name = 'Outfit'
    p_a2_title.font.size = Pt(18)
    p_a2_title.font.bold = True
    p_a2_title.font.color.rgb = secondary_color
    p_a2_title.space_after = Pt(10)
    
    p_a2_desc = tf_a2.add_paragraph()
    p_a2_desc.text = "Calculates surge bounds (utilization > 80% surges up to ₹25) and discount bounds (utilization < 30% discounts down to ₹10). Simulates load response via client Price Elasticity models."
    p_a2_desc.font.name = 'Inter'
    p_a2_desc.font.size = Pt(13)
    p_a2_desc.font.color.rgb = text_light
    p_a2_desc.space_after = Pt(16)
    
    p_a2_io = tf_a2.add_paragraph()
    p_a2_io.text = "• Inputs: Predicted occupancy, ε bounds\n• Outputs: Dynamic tariff curve (₹/kWh)"
    p_a2_io.font.name = 'Fira Code'
    p_a2_io.font.size = Pt(11)
    p_a2_io.font.color.rgb = text_muted

    # Agent 3
    box_a3 = slide3.shapes.add_textbox(Inches(8.8), Inches(1.8), Inches(3.6), Inches(4.8))
    tf_a3 = box_a3.text_frame
    tf_a3.word_wrap = True
    p_a3_title = tf_a3.paragraphs[0]
    p_a3_title.text = "3. Monitoring Agent"
    p_a3_title.font.name = 'Outfit'
    p_a3_title.font.size = Pt(18)
    p_a3_title.font.bold = True
    p_a3_title.font.color.rgb = accent_color
    p_a3_title.space_after = Pt(10)
    
    p_a3_desc = tf_a3.add_paragraph()
    p_a3_desc.text = "Supervises overall operational outcomes at the end of each daily simulation episode. Tunes elasticity ε bounds. Intervenes and lowers ε values if revenue drop limits are exceeded (>10% loss vs base)."
    p_a3_desc.font.name = 'Inter'
    p_a3_desc.font.size = Pt(13)
    p_a3_desc.font.color.rgb = text_light
    p_a3_desc.space_after = Pt(16)
    
    p_a3_io = tf_a3.add_paragraph()
    p_a3_io.text = "• Inputs: Revenue gain, peak reductions\n• Outputs: Tuned elasticity bounds"
    p_a3_io.font.name = 'Fira Code'
    p_a3_io.font.size = Pt(11)
    p_a3_io.font.color.rgb = text_muted

    # ==========================================
    # SLIDE 4: Preprocessing & Feature Pipeline
    # ==========================================
    slide4 = prs.slides.add_slide(slide_layout)
    set_background(slide4)
    add_slide_header(slide4, "Data Preprocessing & Feature Pipeline", "3. FEATURE PIPELINE")
    
    # Left Column
    leftBox4 = slide4.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_left4 = leftBox4.text_frame
    tf_left4.word_wrap = True
    tf_left4.margin_left = tf_left4.margin_right = tf_left4.margin_top = tf_left4.margin_bottom = 0
    
    p_lh4 = tf_left4.paragraphs[0]
    p_lh4.text = "Data Preparation Decisions"
    p_lh4.font.name = 'Outfit'
    p_lh4.font.size = Pt(20)
    p_lh4.font.bold = True
    p_lh4.font.color.rgb = secondary_color
    p_lh4.space_after = Pt(14)
    
    bullets_prep = [
        "ACN Workplace: Grouped discrete charging sessions into active hourly occupancy and demand arrays.",
        "Shenzhen UrbanEV: Reshaped massive spatial matrices (2.13M row vectors) into hourly time-series format.",
        "INR Rupee Normalization: Multiplied raw dollar/yuan prices by a factor of 15.0 to simulate standard local grids (average base tariff: ₹15.00/kWh)."
    ]
    add_bullets(tf_left4, bullets_prep, font_size=13, space_after=12)
    
    # Right Column
    rightBox4 = slide4.shapes.add_textbox(Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_right4 = rightBox4.text_frame
    tf_right4.word_wrap = True
    tf_right4.margin_left = tf_right4.margin_right = tf_right4.margin_top = tf_right4.margin_bottom = 0
    
    p_rh4 = tf_right4.paragraphs[0]
    p_rh4.text = "Engineered Features"
    p_rh4.font.name = 'Outfit'
    p_rh4.font.size = Pt(20)
    p_rh4.font.bold = True
    p_rh4.font.color.rgb = secondary_color
    p_rh4.space_after = Pt(14)
    
    bullets_feats = [
        "Charger Utilization Rate: Calculated as active hourly charging load divided by total charger capacity.",
        "Queue Length Proxy: max(0, Occupancy - Capacity) to model charger backlog congestion.",
        "Auto-Regressive Lags: Integrated 1-hour, 2-hour, and 24-hour lags, with 3-hour rolling averages, capturing auto-regressive demand trends."
    ]
    add_bullets(tf_right4, bullets_feats, font_size=13, space_after=12)

    # ==========================================
    # SLIDE 5: Exploratory Data Analysis (EDA)
    # ==========================================
    slide5 = prs.slides.add_slide(slide_layout)
    set_background(slide5)
    add_slide_header(slide5, "Exploratory Data Analysis (EDA)", "4. EXPLORATORY DATA ANALYSIS")
    
    # Left Column
    leftBox5 = slide5.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_left5 = leftBox5.text_frame
    tf_left5.word_wrap = True
    tf_left5.margin_left = tf_left5.margin_right = tf_left5.margin_top = tf_left5.margin_bottom = 0
    
    p_lh5 = tf_left5.paragraphs[0]
    p_lh5.text = "Visualizing User Demand Profiles"
    p_lh5.font.name = 'Outfit'
    p_lh5.font.size = Pt(20)
    p_lh5.font.bold = True
    p_lh5.font.color.rgb = secondary_color
    p_lh5.space_after = Pt(14)
    
    bullets_eda = [
        "ACN Caltech: Strong weekday business hour peaks (8 AM - 4 PM) as employees plug in at workplace chargers; drops to near-zero on weekends.",
        "UrbanEV Shenzhen: Bimodal commute peaks around morning hours (8 AM - 10 AM) and early evening (6 PM - 9 PM) return intervals.",
        "Flat Rate Congestion: Fixed tariffs fail to reflect localized grid capacity, resulting in severe peak congestion while chargers sit idle off-peak."
    ]
    add_bullets(tf_left5, bullets_eda, font_size=13, space_after=12)
    
    # Right Column: Image fallback
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    eda_img_path = os.path.join(project_dir, "outputs", "eda_profile.png")
    if os.path.exists(eda_img_path):
        slide5.shapes.add_picture(eda_img_path, Inches(6.8), Inches(1.8), Inches(5.6), Inches(3.7))
    else:
        rightBox5 = slide5.shapes.add_textbox(Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
        tf_right5 = rightBox5.text_frame
        tf_right5.word_wrap = True
        
        p_rh5 = tf_right5.paragraphs[0]
        p_rh5.text = "Demand Profile Chart Hook"
        p_rh5.font.name = 'Outfit'
        p_rh5.font.size = Pt(20)
        p_rh5.font.bold = True
        p_rh5.font.color.rgb = secondary_color
        p_rh5.space_after = Pt(14)
        
        p_desc5 = tf_right5.add_paragraph()
        p_desc5.text = "An interactive line graph showing these daily occupancy trends is active in the web dashboard, demonstrating the contrast between workplace charging and city public grids."
        p_desc5.font.name = 'Inter'
        p_desc5.font.size = Pt(14)
        p_desc5.font.color.rgb = text_light

    # ==========================================
    # SLIDE 6: Demand Prediction Accuracy
    # ==========================================
    slide6 = prs.slides.add_slide(slide_layout)
    set_background(slide6)
    add_slide_header(slide6, "Demand Prediction Accuracy", "5. FORECASTING ACCURACY")
    
    # 4 columns for metrics
    metrics = [
        ("UrbanEV Occupancy R²", "98.68%", "Highly predictive spatial-temporal consistency"),
        ("UrbanEV Volume R²", "91.07%", "Robust regression over aggregated loads"),
        ("ACN Occupancy R²", "95.24%", "Predictive accuracy over workplace schedules"),
        ("ACN Charging Volume R²", "80.57%", "Captures high-volatility session curves")
    ]
    
    for idx, (m_title, m_val, m_desc) in enumerate(metrics):
        box_m = slide6.shapes.add_textbox(Inches(0.8 + idx * 2.9), Inches(1.8), Inches(2.7), Inches(4.8))
        tf_m = box_m.text_frame
        tf_m.word_wrap = True
        
        p_mt = tf_m.paragraphs[0]
        p_mt.text = m_title
        p_mt.font.name = 'Outfit'
        p_mt.font.size = Pt(16)
        p_mt.font.bold = True
        p_mt.font.color.rgb = text_light
        p_mt.space_after = Pt(10)
        
        p_mv = tf_m.add_paragraph()
        p_mv.text = m_val
        p_mv.font.name = 'Outfit'
        p_mv.font.size = Pt(36)
        p_mv.font.bold = True
        p_mv.font.color.rgb = primary_color
        p_mv.space_after = Pt(12)
        
        p_md = tf_m.add_paragraph()
        p_md.text = m_desc
        p_md.font.name = 'Inter'
        p_md.font.size = Pt(12)
        p_md.font.color.rgb = text_muted

    # ==========================================
    # SLIDE 7: Tariff Pricing Engine
    # ==========================================
    slide7 = prs.slides.add_slide(slide_layout)
    set_background(slide7)
    add_slide_header(slide7, "Tariff Pricing Engine", "6. DYNAMIC TARIFF LOGIC")
    
    # Left Column
    leftBox7 = slide7.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_left7 = leftBox7.text_frame
    tf_left7.word_wrap = True
    tf_left7.margin_left = tf_left7.margin_right = tf_left7.margin_top = tf_left7.margin_bottom = 0
    
    p_lh7 = tf_left7.paragraphs[0]
    p_lh7.text = "Surge & Discount Boundaries"
    p_lh7.font.name = 'Outfit'
    p_lh7.font.size = Pt(20)
    p_lh7.font.bold = True
    p_lh7.font.color.rgb = secondary_color
    p_lh7.space_after = Pt(14)
    
    bullets_tar = [
        "Surge Pricing Boundary: Triggered when predicted utilization exceeds 80%. Linearly surcharges tariff from ₹15 up to a cap of ₹25/kWh.",
        "Discount Pricing Boundary: Triggered when predicted utilization drops below 30%. Linearly decreases tariff from ₹15 down to a floor of ₹10/kWh.",
        "Baseline Zone: Keeps price flat at ₹15.00/kWh during normal load states (30% to 80% utilization)."
    ]
    add_bullets(tf_left7, bullets_tar, font_size=13, space_after=12)
    
    # Right Column
    rightBox7 = slide7.shapes.add_textbox(Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_right7 = rightBox7.text_frame
    tf_right7.word_wrap = True
    tf_right7.margin_left = tf_right7.margin_right = tf_right7.margin_top = tf_right7.margin_bottom = 0
    
    p_rh7 = tf_right7.paragraphs[0]
    p_rh7.text = "Price Elasticity of Demand (PED)"
    p_rh7.font.name = 'Outfit'
    p_rh7.font.size = Pt(20)
    p_rh7.font.bold = True
    p_rh7.font.color.rgb = secondary_color
    p_rh7.space_after = Pt(14)
    
    p_eq7 = tf_right7.add_paragraph()
    p_eq7.text = "D_elastic = D_predicted * (1 - elasticity * (P_dynamic - P_baseline) / P_baseline)"
    p_eq7.font.name = 'Fira Code'
    p_eq7.font.size = Pt(12)
    p_eq7.font.bold = True
    p_eq7.font.color.rgb = primary_color
    p_eq7.space_after = Pt(14)
    
    bullets_elast = [
        "Shaves peak load by shifting elastic drivers away from surge time intervals.",
        "Fills off-peak charger valleys using dynamic discount rates.",
        "The Monitoring Agent dynamically tunes the elasticity coefficient ε over training epochs."
    ]
    add_bullets(tf_right7, bullets_elast, font_size=13, space_after=12)

    # ==========================================
    # SLIDE 8: Closed-Loop Feedback & Outcomes
    # ==========================================
    slide8 = prs.slides.add_slide(slide_layout)
    set_background(slide8)
    add_slide_header(slide8, "Closed-Loop Feedback & Grid Outcomes", "7. MONITORING OUTCOMES")
    
    # Left Column
    leftBox8 = slide8.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_left8 = leftBox8.text_frame
    tf_left8.word_wrap = True
    tf_left8.margin_left = tf_left8.margin_right = tf_left8.margin_top = tf_left8.margin_bottom = 0
    
    p_lh8 = tf_left8.paragraphs[0]
    p_lh8.text = "Simulation Core Results"
    p_lh8.font.name = 'Outfit'
    p_lh8.font.size = Pt(20)
    p_lh8.font.bold = True
    p_lh8.font.color.rgb = secondary_color
    p_lh8.space_after = Pt(14)
    
    bullets_out = [
        "Off-Peak Valley Uplift: Dynamic pricing stimulates low-demand hours, increasing valley volume by +2.09%.",
        "Peak Load Reduction: Dynamic pricing shaves peak congestion load by up to 15.42%.",
        "Revenue Protection: Bounds overall revenue loss within 2-3% by dynamically reducing ε bounds when grid drops exceed limits."
    ]
    add_bullets(tf_left8, bullets_out, font_size=13, space_after=12)
    
    # Right Column
    rightBox8 = slide8.shapes.add_textbox(Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    tf_right8 = rightBox8.text_frame
    tf_right8.word_wrap = True
    tf_right8.margin_left = tf_right8.margin_right = tf_right8.margin_top = tf_right8.margin_bottom = 0
    
    p_rh8 = tf_right8.paragraphs[0]
    p_rh8.text = "Grid Implications"
    p_rh8.font.name = 'Outfit'
    p_rh8.font.size = Pt(20)
    p_rh8.font.bold = True
    p_rh8.font.color.rgb = secondary_color
    p_rh8.space_after = Pt(14)
    
    bullets_imp = [
        "Grid Reliability: Decongesting chargers reduces transformer heat failures.",
        "Increased Operator ROI: High-capacity chargers see better average utilization.",
        "Solar Generation Matching: Allows scheduling discounts to align directly with regional clean solar peaks."
    ]
    add_bullets(tf_right8, bullets_imp, font_size=13, space_after=12)

    # Save presentation copies to various directories
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    
    # Save to outputs/
    outputs_dir = os.path.join(project_dir, "outputs")
    os.makedirs(outputs_dir, exist_ok=True)
    output_path_out = os.path.join(outputs_dir, "OP26_Analytics_Presentation.pptx")
    prs.save(output_path_out)
    print(f"Presentation saved successfully to {output_path_out}")
    
    # Save to app/
    app_dir = os.path.join(project_dir, "app")
    os.makedirs(app_dir, exist_ok=True)
    output_path_app = os.path.join(app_dir, "OP26_Analytics_Presentation.pptx")
    prs.save(output_path_app)
    print(f"Presentation copy saved successfully to {output_path_app}")
    
    # Save to deck/
    deck_dir = os.path.join(project_dir, "deck")
    os.makedirs(deck_dir, exist_ok=True)
    output_path_deck = os.path.join(deck_dir, "OP26_Analytics_Presentation.pptx")
    prs.save(output_path_deck)
    print(f"Presentation copy saved successfully to {output_path_deck}")

if __name__ == '__main__':
    create_presentation()
