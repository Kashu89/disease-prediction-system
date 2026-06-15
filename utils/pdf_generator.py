# ============================================================
# PDF REPORT GENERATOR
# ============================================================

from datetime import datetime
import io

def generate_pdf_report(user_data: dict, symptoms: list, predictions: list) -> bytes:
    """
    Generate a professional PDF medical report.
    Uses reportlab if available, otherwise generates HTML-based report.
    Returns bytes of the PDF file.
    """
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.colors import HexColor, black, white
        from reportlab.lib.units import inch
        from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, 
                                         Table, TableStyle, HRFlowable)
        from reportlab.lib.enums import TA_CENTER, TA_LEFT
        
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, 
                                rightMargin=0.75*inch, leftMargin=0.75*inch,
                                topMargin=0.75*inch, bottomMargin=0.75*inch)
        
        styles = getSampleStyleSheet()
        story = []
        
        # Color scheme
        primary_blue = HexColor('#1E3A5F')
        accent_teal = HexColor('#00BCD4')
        light_gray = HexColor('#F5F5F5')
        medium_gray = HexColor('#9E9E9E')
        danger_red = HexColor('#F44336')
        success_green = HexColor('#4CAF50')
        warning_orange = HexColor('#FF9800')
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle', parent=styles['Title'],
            fontSize=22, textColor=white,
            alignment=TA_CENTER, spaceAfter=6
        )
        subtitle_style = ParagraphStyle(
            'Subtitle', parent=styles['Normal'],
            fontSize=11, textColor=HexColor('#B0BEC5'),
            alignment=TA_CENTER, spaceAfter=4
        )
        section_style = ParagraphStyle(
            'Section', parent=styles['Heading2'],
            fontSize=13, textColor=primary_blue,
            spaceBefore=12, spaceAfter=6,
            borderPad=4
        )
        body_style = ParagraphStyle(
            'Body', parent=styles['Normal'],
            fontSize=10, textColor=HexColor('#333333'),
            spaceAfter=4, leading=16
        )
        bullet_style = ParagraphStyle(
            'Bullet', parent=styles['Normal'],
            fontSize=10, textColor=HexColor('#444444'),
            spaceAfter=3, leftIndent=15, leading=15
        )
        
        # ─── HEADER ───
        header_data = [
            [Paragraph("🏥 MediPredict AI", title_style)],
            [Paragraph("Disease Prediction Report", subtitle_style)],
            [Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", subtitle_style)]
        ]
        header_table = Table(header_data, colWidths=[6.5*inch])
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), primary_blue),
            ('ROUNDEDCORNERS', [8,8,8,8]),
            ('TOPPADDING', (0,0), (-1,-1), 12),
            ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ]))
        story.append(header_table)
        story.append(Spacer(1, 0.3*inch))
        
        # ─── PATIENT INFORMATION ───
        story.append(Paragraph("📋 Patient Information", section_style))
        story.append(HRFlowable(width="100%", thickness=1, color=accent_teal))
        story.append(Spacer(1, 0.1*inch))
        
        patient_data = [
            ["Full Name", user_data.get("full_name", "N/A"), 
             "Username", user_data.get("username", "N/A")],
            ["Age", str(user_data.get("age", "N/A")), 
             "Gender", user_data.get("gender", "N/A")],
            ["Email", user_data.get("email", "N/A"), 
             "Report Date", datetime.now().strftime("%Y-%m-%d")],
        ]
        
        patient_table = Table(patient_data, colWidths=[1.3*inch, 2*inch, 1.3*inch, 2*inch])
        patient_table.setStyle(TableStyle([
            ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
            ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
            ('FONTNAME', (2,0), (2,-1), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,-1), 10),
            ('TEXTCOLOR', (0,0), (0,-1), primary_blue),
            ('TEXTCOLOR', (2,0), (2,-1), primary_blue),
            ('BACKGROUND', (0,0), (-1,-1), light_gray),
            ('ROWBACKGROUNDS', (0,0), (-1,-1), [white, light_gray]),
            ('GRID', (0,0), (-1,-1), 0.5, HexColor('#E0E0E0')),
            ('PADDING', (0,0), (-1,-1), 8),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        story.append(patient_table)
        story.append(Spacer(1, 0.2*inch))
        
        # ─── REPORTED SYMPTOMS ───
        story.append(Paragraph("🩺 Reported Symptoms", section_style))
        story.append(HRFlowable(width="100%", thickness=1, color=accent_teal))
        story.append(Spacer(1, 0.1*inch))
        
        symptom_text = "  •  ".join([s.title() for s in symptoms])
        story.append(Paragraph(f"<b>Total Symptoms Reported: {len(symptoms)}</b>", body_style))
        
        # Symptoms in colored boxes
        sym_rows = []
        row = []
        for i, sym in enumerate(symptoms):
            row.append(Paragraph(f"• {sym.title()}", bullet_style))
            if len(row) == 3 or i == len(symptoms)-1:
                while len(row) < 3:
                    row.append(Paragraph("", body_style))
                sym_rows.append(row)
                row = []
        
        if sym_rows:
            sym_table = Table(sym_rows, colWidths=[2.1*inch, 2.1*inch, 2.1*inch])
            sym_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), HexColor('#E3F2FD')),
                ('ROWBACKGROUNDS', (0,0), (-1,-1), [HexColor('#E3F2FD'), HexColor('#BBDEFB')]),
                ('GRID', (0,0), (-1,-1), 0.3, HexColor('#90CAF9')),
                ('PADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(sym_table)
        story.append(Spacer(1, 0.2*inch))
        
        # ─── PREDICTION RESULTS ───
        story.append(Paragraph("🔬 AI Prediction Results", section_style))
        story.append(HRFlowable(width="100%", thickness=1, color=accent_teal))
        story.append(Spacer(1, 0.1*inch))
        
        if predictions:
            # Summary table
            pred_header = [["Rank", "Disease Name", "Confidence", "Severity", "Contagious"]]
            pred_rows = []
            for i, pred in enumerate(predictions[:5], 1):
                severity = pred["data"]["severity"]
                conf = pred["confidence"]
                pred_rows.append([
                    str(i),
                    pred["disease"],
                    f"{conf:.1f}%",
                    severity,
                    "Yes" if pred["data"]["contagious"] else "No"
                ])
            
            pred_table = Table(pred_header + pred_rows, 
                              colWidths=[0.5*inch, 2.5*inch, 1.1*inch, 1.1*inch, 1.1*inch])
            pred_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), primary_blue),
                ('TEXTCOLOR', (0,0), (-1,0), white),
                ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, light_gray]),
                ('GRID', (0,0), (-1,-1), 0.5, HexColor('#E0E0E0')),
                ('PADDING', (0,0), (-1,-1), 8),
                ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                ('ALIGN', (1,0), (1,-1), 'LEFT'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ]))
            story.append(pred_table)
            story.append(Spacer(1, 0.2*inch))
            
            # ─── TOP PREDICTION DETAILS ───
            top = predictions[0]
            story.append(Paragraph(f"📌 Primary Diagnosis: {top['disease']}", section_style))
            story.append(HRFlowable(width="100%", thickness=1, color=accent_teal))
            story.append(Spacer(1, 0.1*inch))
            
            story.append(Paragraph(f"<b>Description:</b> {top['data']['description']}", body_style))
            story.append(Spacer(1, 0.1*inch))
            
            # Causes
            story.append(Paragraph("<b>⚠️ Possible Causes:</b>", body_style))
            for cause in top['data']['causes']:
                story.append(Paragraph(f"• {cause}", bullet_style))
            story.append(Spacer(1, 0.1*inch))
            
            # Precautions
            story.append(Paragraph("<b>🛡️ Recommended Precautions:</b>", body_style))
            for prec in top['data']['precautions']:
                story.append(Paragraph(f"• {prec}", bullet_style))
            story.append(Spacer(1, 0.1*inch))
            
            # Medicines
            story.append(Paragraph("<b>💊 Suggested Medicines:</b>", body_style))
            story.append(Paragraph(
                "⚠️ <i>Always consult a qualified physician before taking any medication.</i>",
                ParagraphStyle('Warning', parent=styles['Normal'], fontSize=9, 
                              textColor=danger_red, spaceAfter=4)
            ))
            for med in top['data']['medicines']:
                story.append(Paragraph(f"• {med}", bullet_style))
            story.append(Spacer(1, 0.1*inch))
            
            # Diet
            story.append(Paragraph("<b>🥗 Diet Recommendations:</b>", body_style))
            for diet in top['data']['diet']:
                story.append(Paragraph(f"• {diet}", bullet_style))
        
        story.append(Spacer(1, 0.3*inch))
        
        # ─── DISCLAIMER ───
        disclaimer_style = ParagraphStyle(
            'Disclaimer', parent=styles['Normal'],
            fontSize=9, textColor=medium_gray,
            alignment=TA_CENTER, spaceAfter=4
        )
        story.append(HRFlowable(width="100%", thickness=1, color=medium_gray))
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(
            "⚕️ MEDICAL DISCLAIMER: This report is generated by an AI system for informational purposes only. "
            "It does NOT constitute professional medical advice, diagnosis, or treatment. "
            "Always seek the advice of a qualified healthcare provider with any questions you may have regarding a medical condition.",
            disclaimer_style
        ))
        story.append(Paragraph(
            f"MediPredict AI System | Report ID: {datetime.now().strftime('%Y%m%d%H%M%S')} | Confidential",
            disclaimer_style
        ))
        
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
        
    except ImportError:
        # Fallback: return a simple text-based report as bytes
        report = generate_text_report(user_data, symptoms, predictions)
        return report.encode('utf-8')

def generate_text_report(user_data: dict, symptoms: list, predictions: list) -> str:
    """Generate a text-based report as fallback."""
    lines = [
        "=" * 60,
        "        MEDIPREDICT AI - DISEASE PREDICTION REPORT",
        "=" * 60,
        f"Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
        "",
        "PATIENT INFORMATION",
        "-" * 40,
        f"Name   : {user_data.get('full_name', 'N/A')}",
        f"Age    : {user_data.get('age', 'N/A')}",
        f"Gender : {user_data.get('gender', 'N/A')}",
        f"Email  : {user_data.get('email', 'N/A')}",
        "",
        "REPORTED SYMPTOMS",
        "-" * 40,
    ]
    for sym in symptoms:
        lines.append(f"  • {sym.title()}")
    
    lines.extend(["", "PREDICTION RESULTS", "-" * 40])
    
    if predictions:
        for i, pred in enumerate(predictions[:3], 1):
            lines.append(f"{i}. {pred['disease']} - {pred['confidence']}% confidence")
        
        top = predictions[0]
        lines.extend([
            "",
            f"PRIMARY DIAGNOSIS: {top['disease']}",
            "-" * 40,
            f"Description: {top['data']['description']}",
            "",
            "Precautions:",
        ])
        for p in top['data']['precautions']:
            lines.append(f"  • {p}")
    
    lines.extend([
        "",
        "=" * 60,
        "DISCLAIMER: This is AI-generated. Consult a doctor.",
        "=" * 60
    ])
    
    return "\n".join(lines)
