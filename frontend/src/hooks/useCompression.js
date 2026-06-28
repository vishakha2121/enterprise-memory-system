import { useState, useCallback, useEffect } from 'react';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import { compressionService } from '../services/compressionService';
import toast from 'react-hot-toast';

export const useCompression = () => {
  const queryClient = useQueryClient();
  const [isRunning, setIsRunning] = useState(false);

  // Query: Get compression stats
  const {
    data: stats = {},
    isLoading: loading,
    refetch: fetchStats,
  } = useQuery(
    ['compressionStats'],
    () => compressionService.getStats(),
    {
      staleTime: 30000,
      refetchInterval: 60000,
      onError: (error) => {
        console.error('Failed to fetch compression stats:', error);
      },
    }
  );

  // Query: Analyze patterns
  const {
    data: patterns = {},
    isLoading: analyzing,
    refetch: analyzePatterns,
  } = useQuery(
    ['compressionPatterns'],
    () => compressionService.analyzePatterns(),
    {
      enabled: false,
      onError: (error) => {
        toast.error('Failed to analyze patterns');
        console.error(error);
      },
    }
  );

  // Mutation: Run compression
  const compressMutation = useMutation(
    (data = {}) => compressionService.compressMemories(data.memoryIds, data.threshold),
    {
      onMutate: () => {
        setIsRunning(true);
      },
      onSuccess: (data) => {
        queryClient.invalidateQueries(['compressionStats']);
        toast.success(`Compressed ${data.length} memories!`);
      },
      onError: (error) => {
        toast.error('Failed to compress memories');
        console.error(error);
      },
      onSettled: () => {
        setIsRunning(false);
      },
    }
  );

  // Mutation: Run forgetting
  const forgetMutation = useMutation(
    (data = {}) => compressionService.forgetMemories(data.threshold, data.importanceThreshold),
    {
      onMutate: () => {
        setIsRunning(true);
      },
      onSuccess: (data) => {
        queryClient.invalidateQueries(['compressionStats']);
        toast.success(`Forgot ${data.forgotten_count} memories!`);
      },
      onError: (error) => {
        toast.error('Failed to run forgetting');
        console.error(error);
      },
      onSettled: () => {
        setIsRunning(false);
      },
    }
  );

  // Mutation: Generate summary
  const summaryMutation = useMutation(
    (memoryId) => compressionService.generateSummary(memoryId),
    {
      onSuccess: (data) => {
        toast.success('Summary generated successfully!');
      },
      onError: (error) => {
        toast.error('Failed to generate summary');
        console.error(error);
      },
    }
  );

  return {
    stats,
    loading,
    fetchStats,
    patterns,
    analyzing,
    analyzePatterns,
    runCompression: compressMutation.mutateAsync,
    runForgetting: forgetMutation.mutateAsync,
    generateSummary: summaryMutation.mutateAsync,
    isRunning,
    isCompressing: compressMutation.isLoading,
    isForgetting: forgetMutation.isLoading,
  };
};