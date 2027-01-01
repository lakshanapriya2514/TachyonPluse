
import { useEffect, useState } from "react";

import {
  Activity,
  Cpu,
  Database,
  Clock,
  AlertTriangle
} from "lucide-react";

import FlameGraph from "./FlameGraph";
import "./App.css";

function App() {

  // Differential profiling states
  const [diffResults, setDiffResults] = useState([]);
  const [diffTotal, setDiffTotal] = useState(0);
  const [searchTerm, setSearchTerm] = useState("");

  // Filter differential results
  const filteredResults = diffResults.filter((item) =>
    item.stack.toLowerCase().includes(searchTerm.toLowerCase())
  );

  // WebSocket states
  const [connectionStatus, setConnectionStatus] = useState("Connecting...");
  const [liveMessage, setLiveMessage] = useState("Waiting for server...");

  // Live performance metrics
  const [cpuUsage, setCpuUsage] = useState(0);
  const [memoryUsage, setMemoryUsage] = useState(0);
  const [activeProcesses, setActiveProcesses] = useState(0);
  const [responseTime, setResponseTime] = useState(0);

  // WebSocket connection
  useEffect(() => {

    const socket = new WebSocket("ws://127.0.0.1:8000/ws");

    socket.onopen = () => {
      console.log("WebSocket connected!");
      setConnectionStatus("Connected");
    };

    socket.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);

        console.log("Received message:", data);

        setLiveMessage(data.message ?? "Monitoring active");
        setCpuUsage(data.cpu_usage ?? 0);
        setMemoryUsage(data.memory_usage ?? 0);
        setActiveProcesses(data.active_processes ?? 0);
        setResponseTime(data.response_time ?? 0);

      } catch (error) {
        console.error("Invalid WebSocket data:", error);
      }
    };

    socket.onerror = () => {
      console.log("WebSocket connection error");
      setConnectionStatus("Connection Error");
    };

    socket.onclose = () => {
      console.log("WebSocket disconnected");
      setConnectionStatus("Disconnected");
    };

    return () => {
      socket.close();
    };

  }, []);

  // Fetch differential profiling data
  useEffect(() => {

    fetch("http://127.0.0.1:8000/profile/diff")
      .then((response) => {
        console.log("API status:", response.status);

        if (!response.ok) {
          throw new Error("Failed to fetch differential data");
        }

        return response.json();
      })
      .then((data) => {

        console.log("Full API response:", data);

        setDiffResults(
          Array.isArray(data.top_results) ? data.top_results : []
        );

        setDiffTotal(data.total_stacks_compared ?? 0);

      })
      .catch((error) => {
        console.error("Failed to fetch differential data:", error);
      });

  }, []);

  return (

    <div className="dashboard">

      {/* Sidebar */}
      <aside className="sidebar">

        <h2>⚡ TachyonPulse</h2>

        <nav>
          <p className="active">Dashboard</p>
          <p>Flamegraph</p>
          <p>Processes</p>
          <p>Settings</p>
        </nav>

      </aside>

      {/* Main dashboard */}
      <main className="main-content">

        {/* Header */}
        <header>

          <div>
            <h1>Performance Dashboard</h1>
            <p>Monitor your Python application in real time</p>
          </div>

          <span className="status">
            ● System {connectionStatus}
          </span>

        </header>

        {/* Performance metrics */}
        <section className="stats">

          <div className="stat-card">
            <Cpu size={28} />
            <h3>CPU Usage</h3>
            <h2>{cpuUsage} %</h2>
          </div>

          <div className="stat-card">
            <Database size={28} />
            <h3>Memory Usage</h3>
            <h2>{memoryUsage} MB</h2>
          </div>

          <div className="stat-card">
            <Clock size={28} />
            <h3>Response Time</h3>
            <h2>{responseTime} ms</h2>
          </div>

          <div className="stat-card">
            <Activity size={28} />
            <h3>Active Processes</h3>
            <h2>{activeProcesses}</h2>
          </div>

        </section>

        {/* CPU Flamegraph */}
        <section className="panel flamegraph-panel">

          <h2>CPU Flamegraph</h2>

          <FlameGraph />

        </section>

        {/* Differential profiling */}
        <section className="panel differential-panel">

          <h2>Differential Profiling</h2>

          <input
            type="text"
            placeholder="Search function name..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />

          <p>Total stacks compared: {diffTotal}</p>

          {filteredResults.length > 0 ? (

            filteredResults.map((item, index) => (

              <div key={index} className="diff-item">

                <h4>{item.status}</h4>

                <p>
                  Function: {item.stack.split(";").slice(-2).join(" → ")}
                </p>

                <p>
                  Before: {item.before_samples} samples
                </p>

                <p>
                  After: {item.after_samples} samples
                </p>

                <p>
                  Change: {item.change_percent} percentage points
                </p>

              </div>

            ))

          ) : (

            <p>No matching profiling results found.</p>

          )}

        </section>

        {/* Event loop monitoring */}
        <section className="panel alert-panel">

          <AlertTriangle size={24} />

          <div>

            <h3>Event Loop Monitoring</h3>

            <p>{liveMessage}</p>

            <p>WebSocket Status: {connectionStatus}</p>

          </div>

        </section>

      </main>

    </div>

  );

}

export default App;
