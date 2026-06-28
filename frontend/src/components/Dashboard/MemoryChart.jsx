import React, { useState, useEffect } from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  Area,
  AreaChart,
} from 'recharts';
import { useMemory } from '../../hooks/useMemory';

const MemoryChart = () => {
  const { memoryStats } = useMemory();
  const [data, setData] = useState([]);

  useEffect(() => {
    // Sample data - replace with actual data
    const sampleData = Array.from({ length: 30 }, (_, i) => ({
      day: `Day ${i + 1}`,
      memories: Math.floor(Math.random() * 50) + 10,
      compressed: Math.floor(Math.random() * 30) + 5,
    }));
    setData(sampleData);
  }, []);

  return (
    <div className="bg-dark-800 rounded-xl border border-dark-700 p-6">
      <h3 className="text-lg font-semibold text-white mb-4">Memory Activity</h3>
      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={data}>
            <defs>
              <linearGradient id="colorMemories" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#6366f1" stopOpacity={0.3} />
                <stop offset="95%" stopColor="#6366f1" stopOpacity={0} />
              </linearGradient>
              <linearGradient id="colorCompressed" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#10b981" stopOpacity={0.3} />
                <stop offset="95%" stopColor="#10b981" stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis dataKey="day" stroke="#94a3b8" fontSize={12} />
            <YAxis stroke="#94a3b8" fontSize={12} />
            <Tooltip
              contentStyle={{
                backgroundColor: '#1e293b',
                border: '1px solid #334155',
                borderRadius: '8px',
                color: '#f1f5f9',
              }}
            />
            <Legend />
            <Area
              type="monotone"
              dataKey="memories"
              stroke="#6366f1"
              fill="url(#colorMemories)"
              name="Total Memories"
            />
            <Area
              type="monotone"
              dataKey="compressed"
              stroke="#10b981"
              fill="url(#colorCompressed)"
              name="Compressed"
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default MemoryChart;