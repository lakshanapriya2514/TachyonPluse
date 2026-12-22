
import { useEffect, useRef } from "react";
import * as d3 from "d3";
import flamegraph from "d3-flame-graph";
import "../node_modules/d3-flame-graph/dist/d3-flamegraph.css";
import profilingData from "./flamegraph.json";

function FlameGraph() {
  const chartRef = useRef(null);

  useEffect(() => {
    const chart = flamegraph()
      .width(900)
      .cellHeight(25)
      .transitionDuration(500)
      .sort(true);

    d3.select(chartRef.current)
      .datum(profilingData)
      .call(chart);

    return () => {
      d3.select(chartRef.current).selectAll("*").remove();
    };
  }, []);

  return (
    <div>
      <h2>CPU Flamegraph</h2>
      <div ref={chartRef} />
    </div>
  );
}

export default FlameGraph;
