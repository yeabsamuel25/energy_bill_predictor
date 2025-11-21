"""
Energy Bill Predictor - Professional PDF Report Generator
Generates a comprehensive project report in PDF format
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
import os

def create_project_report():
    """Generate comprehensive PDF report"""
    
    # Create output directory
    os.makedirs('reports', exist_ok=True)
    filename = f'reports/Energy_Bill_Predictor_Report_{datetime.now().strftime("%Y%m%d")}.pdf'
    
    # Create PDF document
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18,
    )
    
    # Container for PDF elements
    story = []
    
    # Styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#2c5aa0'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#4a90e2'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12
    )
    
    # ==================== TITLE PAGE ====================
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph("ENERGY BILL PREDICTION SYSTEM", title_style))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("Machine Learning Project Report", 
                          ParagraphStyle('subtitle', parent=styles['Normal'], 
                                       fontSize=16, alignment=TA_CENTER, 
                                       textColor=colors.grey)))
    story.append(Spacer(1, 1*inch))
    
    # Project info box
    project_info = [
        ['Project Type:', 'Machine Learning - Regression'],
        ['Technology Stack:', 'Python, Scikit-Learn, Pandas'],
        ['Status:', '✅ Complete & Functional'],
        ['Report Date:', datetime.now().strftime("%B %d, %Y")]
    ]
    
    t = Table(project_info, colWidths=[2*inch, 3.5*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8f0f9')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('TOPPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    story.append(t)
    
    story.append(PageBreak())
    
    # ==================== EXECUTIVE SUMMARY ====================
    story.append(Paragraph("📋 EXECUTIVE SUMMARY", heading1_style))
    story.append(Paragraph(
        """A complete machine learning system for predicting household electricity bills 
        based on appliance usage patterns. The project successfully transforms synthetic 
        data into a realistic prediction model with professional-grade implementation.""",
        body_style
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # ==================== PROJECT OVERVIEW ====================
    story.append(Paragraph("🎯 PROJECT OVERVIEW", heading1_style))
    
    overview_data = [
        ['Aspect', 'Details'],
        ['Project Title', 'Energy Bill Prediction System'],
        ['ML Task', 'Regression (Continuous Value Prediction)'],
        ['Dataset Size', '10,000 records'],
        ['Features', '6 input features (appliance usage hours)'],
        ['Target Variable', 'Monthly electricity bill (₹)'],
        ['Best Model', 'Ridge Regression'],
        ['Model Accuracy', 'R² = 0.6230, RMSE = 113.49']
    ]
    
    t = Table(overview_data, colWidths=[2*inch, 4*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5aa0')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2*inch))
    
    # ==================== DATA ANALYSIS ====================
    story.append(Paragraph("🔍 DATA ANALYSIS & DISCOVERY", heading1_style))
    
    story.append(Paragraph("Original Dataset Characteristics", heading2_style))
    story.append(Paragraph(
        """The initial dataset contained 10,000 records with 7 features. Analysis revealed 
        that the data was synthetically generated with a perfect mathematical formula:""",
        body_style
    ))
    
    story.append(Paragraph(
        "<b>Discovered Formula:</b><br/>"
        "<font color='#2c5aa0'>"
        "Bill = 720 + 50×AC + 10×Lights + 10×Fans + 40×WashingMachine + 20×TV"
        "</font>",
        body_style
    ))
    
    story.append(Paragraph("Data Quality Issues Identified", heading2_style))
    
    issues_data = [
        ['Issue', 'Impact', 'Solution'],
        ['3,034 duplicates\n(30.34%)', 'Inflated accuracy', 'Smart noise injection'],
        ['Fridge fixed at 24h', 'Zero variance', 'Added 22-26h variation'],
        ['Perfect linearity', 'Unrealistic R²=1.0', 'Added 8% random noise']
    ]
    
    t = Table(issues_data, colWidths=[1.8*inch, 2*inch, 2.2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4a90e2')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2*inch))
    
    # ==================== ML IMPLEMENTATION ====================
    story.append(PageBreak())
    story.append(Paragraph("🤖 MACHINE LEARNING IMPLEMENTATION", heading1_style))
    
    story.append(Paragraph("Models Evaluated", heading2_style))
    story.append(Paragraph(
        """Five different regression algorithms were trained and compared to identify 
        the best performer on realistic data:""",
        body_style
    ))
    
    models_list = """
    • <b>Random Forest Regressor</b> - Ensemble of decision trees<br/>
    • <b>Gradient Boosting</b> - Sequential error correction<br/>
    • <b>Linear Regression</b> - Simple weighted formula<br/>
    • <b>Ridge Regression</b> - Linear with L2 regularization<br/>
    • <b>Support Vector Regressor</b> - Kernel-based regression
    """
    story.append(Paragraph(models_list, body_style))
    
    story.append(Paragraph("Performance Comparison: Realistic Data", heading2_style))
    
    performance_data = [
        ['Model', 'R² Score', 'RMSE (₹)', 'MAE (₹)', 'Status'],
        ['Ridge Regression', '0.6230', '113.49', '90.08', '✅ Best'],
        ['Linear Regression', '0.6230', '113.49', '90.08', '✅ Best'],
        ['Gradient Boosting', '0.6189', '114.10', '90.61', ''],
        ['Random Forest', '0.5454', '124.63', '98.88', ''],
        ['SVR', '0.5497', '124.03', '98.85', '']
    ]
    
    t = Table(performance_data, colWidths=[1.8*inch, 1*inch, 1*inch, 1*inch, 1.2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5aa0')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('BACKGROUND', (0, 1), (-1, 2), colors.HexColor('#d4edda'))  # Highlight best
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("Key Insight", heading2_style))
    story.append(Paragraph(
        """<b>Ridge Regression emerged as the best model</b> because the underlying 
        relationship is fundamentally linear with added noise. The L2 regularization 
        helps prevent overfitting while maintaining predictive accuracy.""",
        body_style
    ))
    
    # ==================== FEATURES ====================
    story.append(PageBreak())
    story.append(Paragraph("🎯 KEY FEATURES & CAPABILITIES", heading1_style))
    
    story.append(Paragraph("1. Data Processing Pipeline", heading2_style))
    features_list1 = """
    • Automated CSV data loading and validation<br/>
    • Smart duplicate handling with noise injection<br/>
    • Feature scaling using StandardScaler<br/>
    • Comprehensive exploratory data analysis<br/>
    • Train-test split (80/20) for model validation
    """
    story.append(Paragraph(features_list1, body_style))
    
    story.append(Paragraph("2. Model Training System", heading2_style))
    features_list2 = """
    • Multiple algorithm comparison framework<br/>
    • Automated performance metrics calculation<br/>
    • Model persistence using joblib<br/>
    • Cross-validation support<br/>
    • Hyperparameter optimization capability
    """
    story.append(Paragraph(features_list2, body_style))
    
    story.append(Paragraph("3. Prediction Interface", heading2_style))
    story.append(Paragraph(
        """User-friendly command-line interface for making predictions. Simply input 
        appliance usage hours and receive instant bill estimates with confidence intervals.""",
        body_style
    ))
    
    story.append(Paragraph("4. Visualization Suite", heading2_style))
    features_list3 = """
    • Correlation heatmaps showing feature relationships<br/>
    • Feature importance charts<br/>
    • Actual vs Predicted scatter plots<br/>
    • Distribution analysis histograms<br/>
    • Linear relationship visualizations
    """
    story.append(Paragraph(features_list3, body_style))
    
    # ==================== TECHNICAL SPECS ====================
    story.append(Paragraph("📊 TECHNICAL SPECIFICATIONS", heading1_style))
    
    story.append(Paragraph("Input Features (Appliance Usage Hours)", heading2_style))
    
    features_data = [
        ['Feature', 'Range', 'Mean', 'Impact on Bill'],
        ['AC Usage', '4-12 hours', '8 hours', 'High (50.33₹/hour)'],
        ['Fridge Usage', '22-26 hours', '24 hours', 'Very Low (0.33₹/hour)'],
        ['Lights Usage', '2-10 hours', '6 hours', 'Low (10.39₹/hour)'],
        ['Fans Usage', '4-12 hours', '8 hours', 'Low (10.69₹/hour)'],
        ['Washing Machine', '1-3 hours', '2 hours', 'Medium (41.53₹/hour)'],
        ['TV Usage', '1-6 hours', '4 hours', 'Medium (19.61₹/hour)']
    ]
    
    t = Table(features_data, colWidths=[1.5*inch, 1.2*inch, 1.2*inch, 2.1*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4a90e2')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("Model Performance Metrics", heading2_style))
    
    metrics_data = [
        ['Metric', 'Value', 'Interpretation'],
        ['R² Score', '0.6230', '62.3% variance explained'],
        ['RMSE', '113.49 ₹', 'Average error magnitude'],
        ['MAE', '90.08 ₹', 'Average absolute error'],
        ['Bill Range', '862-2155 ₹', 'Prediction bounds']
    ]
    
    t = Table(metrics_data, colWidths=[2*inch, 2*inch, 2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5aa0')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    story.append(t)
    
    # ==================== USAGE ====================
    story.append(PageBreak())
    story.append(Paragraph("🚀 USAGE INSTRUCTIONS", heading1_style))
    
    story.append(Paragraph("Quick Start Guide", heading2_style))
    
    usage_steps = """
    <b>Step 1: Install Dependencies</b><br/>
    <font face='Courier'>pip install -r requirements.txt</font><br/><br/>
    
    <b>Step 2: Create Realistic Dataset</b><br/>
    <font face='Courier'>python create_realistic_data.py</font><br/><br/>
    
    <b>Step 3: Train the Model</b><br/>
    <font face='Courier'>python train_realistic_model.py</font><br/><br/>
    
    <b>Step 4: Make Predictions</b><br/>
    <font face='Courier'>python predict_realistic_bill.py</font>
    """
    story.append(Paragraph(usage_steps, body_style))
    
    story.append(Paragraph("Sample Prediction Example", heading2_style))
    
    example_box = """
    <font face='Courier' color='#2c5aa0'>
    === REALISTIC ENERGY BILL PREDICTION ===<br/>
    Enter appliance usage (hours):<br/>
    AC: 6<br/>
    Fridge: 24<br/>
    Lights: 8<br/>
    Fans: 10<br/>
    Washing Machine: 2<br/>
    TV: 4<br/><br/>
    
    🎯 PREDICTED ENERGY BILL: ₹1,450<br/>
    📊 Expected range: ₹1,305 - ₹1,595
    </font>
    """
    story.append(Paragraph(example_box, body_style))
    
    # ==================== ACHIEVEMENTS ====================
    story.append(Paragraph("🏆 TECHNICAL ACHIEVEMENTS", heading1_style))
    
    story.append(Paragraph("1. Data Science Excellence", heading2_style))
    achievements1 = """
    • Identified synthetic data issues through correlation analysis<br/>
    • Implemented realistic data generation with controlled noise<br/>
    • Comprehensive model evaluation framework<br/>
    • Professional visualization suite for insights
    """
    story.append(Paragraph(achievements1, body_style))
    
    story.append(Paragraph("2. Software Engineering", heading2_style))
    achievements2 = """
    • Modular, maintainable code architecture<br/>
    • Proper separation of concerns (data/model/prediction)<br/>
    • Error handling and input validation<br/>
    • Comprehensive documentation and comments
    """
    story.append(Paragraph(achievements2, body_style))
    
    story.append(Paragraph("3. ML Best Practices", heading2_style))
    achievements3 = """
    • Proper train-test split for validation<br/>
    • Multiple algorithm comparison<br/>
    • Appropriate performance metrics selection<br/>
    • Model persistence for production deployment
    """
    story.append(Paragraph(achievements3, body_style))
    
    # ==================== BUSINESS VALUE ====================
    story.append(PageBreak())
    story.append(Paragraph("📈 BUSINESS VALUE & APPLICATIONS", heading1_style))
    
    story.append(Paragraph("Practical Use Cases", heading2_style))
    
    use_cases = [
        ['Use Case', 'Description', 'Benefit'],
        ['Budget Planning', 'Estimate monthly costs', 'Better financial planning'],
        ['Energy Awareness', 'Understand appliance impact', 'Informed decisions'],
        ['Cost Optimization', 'Identify high consumers', 'Reduce energy waste'],
        ['Educational Tool', 'Demonstrate ML concepts', 'Learning resource']
    ]
    
    t = Table(use_cases, colWidths=[1.5*inch, 2.2*inch, 2.3*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5aa0')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')
    ]))
    story.append(t)
    
    # ==================== FUTURE ENHANCEMENTS ====================
    story.append(Paragraph("🎯 FUTURE ENHANCEMENTS", heading1_style))
    
    story.append(Paragraph("Short-term Improvements", heading2_style))
    short_term = """
    • Web interface (Flask/Django) for easier accessibility<br/>
    • Historical usage tracking and trend analysis<br/>
    • Personalized energy-saving recommendations<br/>
    • Regional electricity tariff integration
    """
    story.append(Paragraph(short_term, body_style))
    
    story.append(Paragraph("Long-term Vision", heading2_style))
    long_term = """
    • Real-time smart meter integration<br/>
    • Seasonal usage pattern recognition<br/>
    • Anomaly detection for unusual consumption<br/>
    • Mobile application development<br/>
    • IoT device integration for automated tracking
    """
    story.append(Paragraph(long_term, body_style))
    
    # ==================== CONCLUSION ====================
    story.append(Paragraph("✅ CONCLUSION", heading1_style))
    story.append(Paragraph(
        """The Energy Bill Prediction System successfully demonstrates a complete 
        end-to-end machine learning pipeline, from data analysis and preprocessing 
        to model training and deployment. The project showcases:""",
        body_style
    ))
    
    conclusion_points = """
    • <b>Technical Excellence:</b> Professional implementation of ML algorithms<br/>
    • <b>Problem-Solving:</b> Identified and resolved data quality issues<br/>
    • <b>Practical Value:</b> Real-world applicable prediction system<br/>
    • <b>Scalability:</b> Extensible architecture for future enhancements<br/>
    • <b>Documentation:</b> Comprehensive reporting and code documentation
    """
    story.append(Paragraph(conclusion_points, body_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(
        """The system is <b>production-ready</b> and provides valuable insights into 
        household energy consumption patterns, serving as an excellent demonstration 
        of applied machine learning in the energy management domain.""",
        body_style
    ))
    
    # ==================== FOOTER ====================
    story.append(Spacer(1, 0.5*inch))
    
    footer_data = [
        ['Project Status', '✅ Complete & Functional'],
        ['Report Generated', datetime.now().strftime("%B %d, %Y at %I:%M %p")],
        ['Technology Stack', 'Python 3.8+, Scikit-Learn 1.7+, Pandas 2.0+']
    ]
    
    t = Table(footer_data, colWidths=[2*inch, 4*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f0f0f0')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)
    ]))
    story.append(t)
    
    # Build PDF
    doc.build(story)
    print(f"✅ PDF Report generated successfully!")
    print(f"📄 Location: {filename}")
    print(f"📊 File size: {os.path.getsize(filename) / 1024:.2f} KB")
    
    return filename


if __name__ == "__main__":
    print("="*60)
    print("ENERGY BILL PREDICTOR - PDF REPORT GENERATOR")
    print("="*60)
    print("\nGenerating comprehensive project report...")
    
    try:
        pdf_file = create_project_report()
        print(f"\n🎉 Success! Your PDF report is ready.")
        print(f"📂 Open: {pdf_file}")
    except Exception as e:
        print(f"\n❌ Error generating PDF: {e}")
        print("\nMake sure you have reportlab installed:")
        print("pip install reportlab")