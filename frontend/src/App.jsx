import { useEffect, useState } from "react";
import axios from "axios";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, PieChart, Pie, Cell
} from "recharts";
import jsPDF from "jspdf";
import autoTable from "jspdf-autotable";
import html2canvas from "html2canvas";


function App() {
  const [predictions, setPredictions] = useState([]);
  const [modelData, setModelData] = useState([]);
  const [sentimentData, setSentimentData] = useState([]);
  const COLORS = ["#0088FE", "#00C49F", "#FFBB28", "#FF8042"];

  useEffect(() => {
    fetchData();

    const interval = setInterval(() => {
      fetchData();
    }, 3000);

    return () => clearInterval(interval);
  }, []);

  const fetchData = async () => {
    const pred = await axios.get("http://127.0.0.1:8000/analytics/predictions");
    const model = await axios.get("http://127.0.0.1:8000/analytics/model-usage");
    const sent = await axios.get("http://127.0.0.1:8000/analytics/sentiment");

    setPredictions(pred.data.data);
    setModelData(model.data.data.map(d => ({
      name: d[0],
      value: d[1]
    })));

    const cleanedSentiment = sent.data.data.map(d => ({
      name: d[0].charAt(0).toUpperCase() + d[0].slice(1).toLowerCase(),
      value: d[1]
    }));

    setSentimentData(cleanedSentiment);
  };

  const downloadPDF = async () => {
    const doc = new jsPDF();

    doc.setFontSize(18);
    doc.text("Hybrid Sentiment AI Report", 14, 20);

    doc.setFontSize(12);
    doc.text(`Total Predictions: ${predictions.length}`, 14, 35);
    doc.text(
      `Models Used: ${modelData.map(m => `${m.name} (${m.value})`).join(", ")}`,
      14,
      45
    );
    doc.text(
      `Sentiments: ${sentimentData.map(s => `${s.name} (${s.value})`).join(", ")}`,
      14,
      55
    );

    // 👇 THIS is where charts should go (OPTIONAL but correct place)
    const chart = document.getElementById("charts-section");

    if (chart) {
      const canvas = await html2canvas(chart);
      const imgData = canvas.toDataURL("image/png");

      doc.addImage(imgData, "PNG", 10, 70, 180, 100);
    }

    autoTable(doc, {
      startY: 180,
      head: [["ID", "Text", "Model", "Sentiment", "Confidence"]],
      body: predictions.map(p => [
        p[0], p[1], p[2], p[3], p[4]
      ])
    });

    doc.save("sentiment-report.pdf");
  };

  return (
    <div style={{padding: "30px", backgroundColor: "#f8fafc",minHeight: "100vh",fontFamily: "'Poppins', sans-serif"}}>
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          marginBottom: "20px"
        }}
      >
        <div>
          <h1
            style={{
              color: "#1e293b",
              margin: 0,
              fontSize: "36px"
            }}
          >
            Hybrid Sentiment AI Dashboard
          </h1>

          <p
            style={{
              color: "#64748b",
              marginTop: "10px",
              fontSize: "16px"
            }}
          >
            Real-time analytics for SVM + BERT Hybrid Model
          </p>
        </div>

        <button
          onClick={downloadPDF}
          style={{
            backgroundColor: "#2563eb",
            color: "white",
            border: "none",
            padding: "12px 20px",
            borderRadius: "8px",
            cursor: "pointer",
            fontWeight: "600",
            height: "fit-content"
          }}
        >
          Download PDF
        </button>
      </div>
      <hr />
      
      <div style={{display: "flex",gap: "20px",marginBottom: "30px",flexWrap: "wrap"}}>
        <div
          style={{
            flex: 1,
            background: "white",
            padding: "20px",
            borderRadius: "12px",
            textAlign: "center",
            boxShadow: "0px 2px 8px rgba(0,0,0,0.1)"
          }}
        >
          <h2 style={{color: "#16a34a",fontSize: "25px",fontWeight: "700",margin: "0"}}>{predictions.length}</h2>
          <p style={{color: "#64748b",marginTop: "8px",fontSize: "14px",fontWeight: "500"}}>Total Predictions</p>
        </div>

        <div
          style={{
            flex: 1,
            background: "white",
            padding: "20px",
            borderRadius: "12px",
            textAlign: "center",
            boxShadow: "0px 2px 8px rgba(0,0,0,0.1)"
          }}
        >
          <h2 style={{color: "#2563eb",fontSize: "25px",fontWeight: "700",margin: "0"}}>{modelData.length}</h2>
          <p style={{color: "#64748b",marginTop: "8px",fontSize: "14px",fontWeight: "500"}}>Models Used</p>
        </div>

        <div
          style={{
            flex: 1,
            background: "white",
            padding: "20px",
            borderRadius: "12px",
            textAlign: "center",
            boxShadow: "0px 2px 8px rgba(0,0,0,0.1)"
          }}
        >
          <h2 style={{color: "#ea580c",fontSize: "25px",fontWeight: "700",margin: "0"}}>{sentimentData.length}</h2>
          <p style={{color: "#64748b",marginTop: "8px",fontSize: "14px",fontWeight: "500"}}>Sentiment Types</p>          
        </div>
      </div>

      <div style={{display: "flex",gap: "20px",marginBottom: "30px",flexWrap: "wrap"}}>
        <div style={{background: "white",padding: "20px",borderRadius: "12px",boxShadow: "0px 2px 8px rgba(0,0,0,0.1)"}}>
          <div
              id="charts-section"
              style={{
                display: "flex",
                gap: "20px",
                marginBottom: "30px",
                flexWrap: "wrap"
              }}
            >
              {/* MODEL USAGE CHART */}
              <div
                style={{
                  background: "white",
                  padding: "20px",
                  borderRadius: "12px",
                  boxShadow: "0px 2px 8px rgba(0,0,0,0.1)"
                }}
              >
                <h3>Model Usage</h3>

                <BarChart width={450} height={300} data={modelData}>
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip />
                  <Bar dataKey="value" fill="#8884d8" />
                </BarChart>
              </div>

              {/* SENTIMENT PIE CHART */}
              <div
                style={{
                  background: "white",
                  padding: "20px",
                  borderRadius: "12px",
                  boxShadow: "0px 2px 8px rgba(0,0,0,0.1)"
                }}
              >
                <h3>Sentiment Distribution</h3>

                <PieChart width={450} height={300}>
                  <Pie
                    data={sentimentData}
                    dataKey="value"
                    nameKey="name"
                    outerRadius={120}
                    label
                  >
                    {sentimentData.map((entry, index) => (
                      <Cell key={index} fill={COLORS[index % COLORS.length]} />
                    ))}
                  </Pie>

                  <Tooltip />
                </PieChart>
              </div>
            </div>
        </div>
      </div>

      <h3>Recent Predictions</h3>
      <table style={{width: "100%",borderCollapse: "collapse",background: "white",
        borderRadius: "12px",overflow: "hidden",boxShadow: "0px 2px 8px rgba(0,0,0,0.1)"}}>
        <thead>
          <tr style={{background: "#2563eb",color: "white"}}>
            <th style={{padding:"12px"}}>ID</th>
            <th style={{padding:"12px"}}>Text</th>
            <th style={{padding:"12px"}}>Model</th>
            <th style={{padding:"12px"}}>Sentiment</th>
            <th style={{padding:"12px"}}>Confidence</th>
            <th style={{padding:"12px"}}>Timestamp</th>
          </tr>
        </thead>
        <tbody>
          {predictions.map((p, i) => (
            <tr key={i} style={{backgroundColor:i % 2 === 0 ? "#ffffff" : "#f8fafc"}}>
              <td style={{padding:"10px"}}>{p[0]}</td>
              <td style={{padding:"10px"}}>{p[1]}</td>
              <td style={{padding:"10px"}}>{p[2]}</td>
              <td style={{color:p[3].toUpperCase() === "NEGATIVE" ? "#dc2626":"#16a34a",fontWeight: "bold",
                fontSize: "16px"}}>{p[3].charAt(0).toUpperCase() + p[3].slice(1).toLowerCase()}</td>
              <td style={{padding:"10px"}}>{p[4]}</td>
              <td style={{padding:"10px"}}>{p[5]}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default App;