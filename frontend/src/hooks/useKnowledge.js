import { useState, useCallback } from 'react';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import { knowledgeService } from '../services/knowledgeService';
import toast from 'react-hot-toast';

export const useKnowledge = () => {
  const queryClient = useQueryClient();
  const [selectedNode, setSelectedNode] = useState(null);

  // Query: Get knowledge graph
  const {
    data: graph = { nodes: [], edges: [] },
    isLoading: loading,
    refetch: fetchGraph,
  } = useQuery(
    ['knowledgeGraph'],
    () => knowledgeService.getGraph(null, 2),
    {
      staleTime: 60000,
      onError: (error) => {
        toast.error('Failed to fetch knowledge graph');
        console.error(error);
      },
    }
  );

  // Query: Get a node
  const useGetNode = (id) => {
    return useQuery(
      ['knowledgeNode', id],
      () => knowledgeService.getNode(id),
      {
        enabled: !!id,
        staleTime: 60000,
        onError: (error) => {
          toast.error('Failed to fetch node');
          console.error(error);
        },
      }
    );
  };

  // Mutation: Create node
  const createNodeMutation = useMutation(
    (data) => knowledgeService.createNode(data),
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['knowledgeGraph']);
        toast.success('Node created successfully!');
      },
      onError: (error) => {
        toast.error('Failed to create node');
        console.error(error);
      },
    }
  );

  // Mutation: Create edge
  const createEdgeMutation = useMutation(
    (data) => knowledgeService.createEdge(data),
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['knowledgeGraph']);
        toast.success('Edge created successfully!');
      },
      onError: (error) => {
        toast.error('Failed to create edge');
        console.error(error);
      },
    }
  );

  // Mutation: Delete node
  const deleteNodeMutation = useMutation(
    (id) => knowledgeService.deleteNode(id),
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['knowledgeGraph']);
        toast.success('Node deleted successfully!');
      },
      onError: (error) => {
        toast.error('Failed to delete node');
        console.error(error);
      },
    }
  );

  // Search graph
  const searchGraph = useCallback(
    async (query) => {
      try {
        const results = await knowledgeService.search(query);
        return results;
      } catch (error) {
        toast.error('Failed to search graph');
        console.error(error);
        return [];
      }
    },
    []
  );

  // Extract knowledge from text
  const extractKnowledge = useCallback(
    async (content) => {
      try {
        const results = await knowledgeService.extractKnowledge(content);
        queryClient.invalidateQueries(['knowledgeGraph']);
        toast.success(`Extracted ${results.length} entities!`);
        return results;
      } catch (error) {
        toast.error('Failed to extract knowledge');
        console.error(error);
        return [];
      }
    },
    [queryClient]
  );

  return {
    graph,
    loading,
    fetchGraph,
    selectedNode,
    setSelectedNode,
    useGetNode,
    createNode: createNodeMutation.mutateAsync,
    createEdge: createEdgeMutation.mutateAsync,
    deleteNode: deleteNodeMutation.mutateAsync,
    searchGraph,
    extractKnowledge,
    isCreating: createNodeMutation.isLoading || createEdgeMutation.isLoading,
  };
};