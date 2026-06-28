import { useState, useCallback } from 'react';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import { memoryService } from '../services/memoryService';
import toast from 'react-hot-toast';

export const useMemory = () => {
  const queryClient = useQueryClient();
  const [searchQuery, setSearchQuery] = useState('');

  // Query: Get all memories
  const {
    data: memories = [],
    isLoading: loading,
    refetch: fetchMemories,
  } = useQuery(
    ['memories', searchQuery],
    () => memoryService.getMemories({ search: searchQuery, limit: 100 }),
    {
      staleTime: 30000,
      onError: (error) => {
        toast.error('Failed to fetch memories');
        console.error(error);
      },
    }
  );

  // Query: Get a single memory
  const useGetMemory = (id) => {
    return useQuery(
      ['memory', id],
      () => memoryService.getMemory(id),
      {
        enabled: !!id,
        staleTime: 60000,
        onError: (error) => {
          toast.error('Failed to fetch memory');
          console.error(error);
        },
      }
    );
  };

  // Mutation: Create memory
  const createMutation = useMutation(
    (data) => memoryService.createMemory(data),
    {
      onSuccess: (data) => {
        queryClient.invalidateQueries(['memories']);
        toast.success('Memory created successfully!');
      },
      onError: (error) => {
        toast.error('Failed to create memory');
        console.error(error);
      },
    }
  );

  // Mutation: Update memory
  const updateMutation = useMutation(
    ({ id, data }) => memoryService.updateMemory(id, data),
    {
      onSuccess: (data) => {
        queryClient.invalidateQueries(['memories', 'memory']);
        toast.success('Memory updated successfully!');
      },
      onError: (error) => {
        toast.error('Failed to update memory');
        console.error(error);
      },
    }
  );

  // Mutation: Delete memory
  const deleteMutation = useMutation(
    (id) => memoryService.deleteMemory(id),
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['memories']);
        toast.success('Memory deleted successfully!');
      },
      onError: (error) => {
        toast.error('Failed to delete memory');
        console.error(error);
      },
    }
  );

  // Mutation: Compress memory
  const compressMutation = useMutation(
    (id) => memoryService.compressMemory(id),
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['memories', 'memory']);
        toast.success('Memory compressed successfully!');
      },
      onError: (error) => {
        toast.error('Failed to compress memory');
        console.error(error);
      },
    }
  );

  // Semantic search
  const semanticSearch = useCallback(
    async (query, limit = 10) => {
      try {
        const results = await memoryService.semanticSearch(query, limit);
        return results;
      } catch (error) {
        toast.error('Failed to perform semantic search');
        console.error(error);
        return [];
      }
    },
    []
  );

  return {
    memories,
    loading,
    fetchMemories,
    useGetMemory,
    createMemory: createMutation.mutateAsync,
    updateMemory: updateMutation.mutateAsync,
    deleteMemory: deleteMutation.mutateAsync,
    compressMemory: compressMutation.mutateAsync,
    semanticSearch,
    searchQuery,
    setSearchQuery,
    isCreating: createMutation.isLoading,
    isUpdating: updateMutation.isLoading,
    isDeleting: deleteMutation.isLoading,
  };
};