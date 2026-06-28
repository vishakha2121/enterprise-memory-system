import React, { useState, useEffect, useRef } from 'react';
import { motion } from 'framer-motion';
import * as d3 from 'd3';
import { FiZoomIn, FiZoomOut, FiMaximize, FiRefreshCw } from 'react-icons/fi';
import { useKnowledge } from '../../hooks/useKnowledge';
import LoadingSpinner from '../Common/LoadingSpinner';

const KnowledgeGraphViewer = ({ onNodeSelect }) => {
  const svgRef = useRef(null);
  const containerRef = useRef(null);
  const { graph, loading, fetchGraph } = useKnowledge();
  const [zoomLevel, setZoomLevel] = useState(1);

  useEffect(() => {
    fetchGraph();
  }, []);

  useEffect(() => {
    if (graph && graph.nodes && graph.nodes.length > 0) {
      renderGraph();
    }
  }, [graph]);

  const renderGraph = () => {
    if (!svgRef.current || !graph) return;

    const width = containerRef.current?.clientWidth || 800;
    const height = 500;

    // Clear previous graph
    d3.select(svgRef.current).selectAll('*').remove();

    const svg = d3.select(svgRef.current)
      .attr('width', width)
      .attr('height', height);

    const g = svg.append('g');

    // Create simulation
    const simulation = d3.forceSimulation(graph.nodes)
      .force('link', d3.forceLink(graph.edges).id(d => d.id).distance(100))
      .force('charge', d3.forceManyBody().strength(-300))
      .force('center', d3.forceCenter(width / 2, height / 2));

    // Draw edges
    const link = g.append('g')
      .selectAll('line')
      .data(graph.edges)
      .enter().append('line')
      .attr('stroke', '#4f46e5')
      .attr('stroke-opacity', 0.6)
      .attr('stroke-width', 2);

    // Draw nodes
    const node = g.append('g')
      .selectAll('circle')
      .data(graph.nodes)
      .enter().append('circle')
      .attr('r', d => d.type === 'memory' ? 25 : 20)
      .attr('fill', d => {
        const colors = {
          memory: '#6366f1',
          entity: '#10b981',
          concept: '#f59e0b',
          event: '#ef4444',
        };
        return colors[d.type] || '#6366f1';
      })
      .attr('stroke', '#1e293b')
      .attr('stroke-width', 2)
      .style('cursor', 'pointer')
      .on('click', (event, d) => {
        if (onNodeSelect) {
          onNodeSelect(d);
        }
      });

    // Add labels
    const label = g.append('g')
      .selectAll('text')
      .data(graph.nodes)
      .enter().append('text')
      .text(d => d.label || d.id)
      .attr('text-anchor', 'middle')
      .attr('dominant-baseline', 'central')
      .attr('font-size', '10px')
      .attr('fill', '#f1f5f9')
      .style('pointer-events', 'none');

    // Update positions
    simulation.on('tick', () => {
      link
        .attr('x1', d => d.source.x)
        .attr('y1', d => d.source.y)
        .attr('x2', d => d.target.x)
        .attr('y2', d => d.target.y);

      node
        .attr('cx', d => d.x)
        .attr('cy', d => d.y);

      label
        .attr('x', d => d.x)
        .attr('y', d => d.y + 30);
    });

    // Add zoom
    const zoom = d3.zoom()
      .scaleExtent([0.5, 2])
      .on('zoom', (event) => {
        g.attr('transform', event.transform);
        setZoomLevel(event.transform.k);
      });

    svg.call(zoom);
  };

  const handleZoomIn = () => {
    const svg = d3.select(svgRef.current);
    const zoom = d3.zoom();
    svg.transition().call(zoom.scaleBy, 1.2);
  };

  const handleZoomOut = () => {
    const svg = d3.select(svgRef.current);
    const zoom = d3.zoom();
    svg.transition().call(zoom.scaleBy, 0.8);
  };

  const handleReset = () => {
    const svg = d3.select(svgRef.current);
    const zoom = d3.zoom();
    svg.transition().call(zoom.transform, d3.zoomIdentity);
  };

  if (loading) {
    return <LoadingSpinner />;
  }

  return (
    <div className="bg-dark-800 rounded-xl border border-dark-700 p-4">
      <div className="flex justify-between items-center mb-4">
        <div>
          <h3 className="text-lg font-semibold text-white">Knowledge Graph</h3>
          <p className="text-sm text-gray-400">
            {graph?.nodes?.length || 0} nodes, {graph?.edges?.length || 0} relationships
          </p>
        </div>
        <div className="flex gap-2">
          <button
            onClick={handleZoomIn}
            className="p-2 bg-dark-700 hover:bg-dark-600 rounded-lg transition-colors"
          >
            <FiZoomIn className="w-4 h-4 text-gray-400" />
          </button>
          <button
            onClick={handleZoomOut}
            className="p-2 bg-dark-700 hover:bg-dark-600 rounded-lg transition-colors"
          >
            <FiZoomOut className="w-4 h-4 text-gray-400" />
          </button>
          <button
            onClick={handleReset}
            className="p-2 bg-dark-700 hover:bg-dark-600 rounded-lg transition-colors"
          >
            <FiMaximize className="w-4 h-4 text-gray-400" />
          </button>
          <button
            onClick={() => fetchGraph()}
            className="p-2 bg-dark-700 hover:bg-dark-600 rounded-lg transition-colors"
          >
            <FiRefreshCw className="w-4 h-4 text-gray-400" />
          </button>
        </div>
      </div>

      <div ref={containerRef} className="w-full overflow-hidden rounded-lg bg-dark-900/50">
        <svg ref={svgRef} style={{ width: '100%', height: '500px' }} />
      </div>

      <div className="mt-3 flex justify-between text-xs text-gray-500">
        <span>Zoom: {(zoomLevel * 100).toFixed(0)}%</span>
        <span>Click on a node to view details</span>
      </div>
    </div>
  );
};

export default KnowledgeGraphViewer;