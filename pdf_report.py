import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from datetime import datetime


def generate_pdf(download_data, upload_data):
    if not download_data:
        return

    # Generate graph image
    graph_file = "network_graph.png"

    plt.figure()
    plt.plot(download_data, label="Download (Mbps)")
    plt.plot(upload_data, label="Upload (Mbps)")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Speed (Mbps)")
    plt.title("Network Speed Graph")
    plt.legend()
    plt.savefig(graph_file)
    plt.close()

    # Create PDF
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    pdf_file = f"Network_Report_{timestamp}.pdf"

    doc = SimpleDocTemplate(pdf_file)
    elements = []

    styles = getSampleStyleSheet()
    elements.append(Paragraph("Network Monitoring Report", styles["Title"]))
    elements.append(Spacer(1, 0.5 * inch))
    elements.append(Image(graph_file, width=6 * inch, height=4 * inch))

    doc.build(elements)

    return pdf_file