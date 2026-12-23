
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
  return (
    <div className="dashboard">

      <aside className="sidebar">
        <h2>⚡ TachyonPulse</h2>

        <nav>
          <p className="active">Dashboard</p>
          <p>Flamegraph</p>
          <p>Processes</p>
          <p>Settings</p>
        </nav>
      </aside>

      <main className="main-content">

        <header>
          <div>
            <h1>Performance Dashboard</h1>
            <p>Monitor your Python application in real time</p>
          </div>

          <span className="status">
            ● System Online
          </span>
        </header>

        <section className="stats">

          <div className="stat-card">
            <Cpu size={28} />
            <h3>CPU Usage</h3>
            <h2>-- %</h2>
          </div>

          <div className="stat-card">
            <Database size={28} />
            <h3>Memory Usage</h3>
            <h2>-- MB</h2>
          </div>

          <div className="stat-card">
            <Clock size={28} />
            <h3>Response Time</h3>
            <h2>-- ms</h2>
          </div>

          <div className="stat-card">
            <Activity size={28} />
            <h3>Active Processes</h3>
            <h2>--</h2>
          </div>

        </section>

        {/* CPU Flamegraph */}
        <section className="panel flamegraph-panel">
          <h2>CPU Flamegraph</h2>

          <FlameGraph />
        </section>

        {/* Event Loop Monitoring */}
        <section className="panel alert-panel">
          <AlertTriangle size={24} />

          <div>
            <h3>Event Loop Monitoring</h3>
            <p>No live blocker data connected yet.</p>
          </div>
        </section>

      </main>
    </div>
  );
}

export default App;
