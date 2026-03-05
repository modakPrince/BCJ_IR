def pagerank(graph, damping_factor=0.85, epsilon=1.0e-8, max_iterations=100):
    """
    Compute the PageRank of nodes in the graph.

    :param graph: A dictionary representing the graph where keys are page IDs and values are lists of outgoing links.
    :param damping_factor: The damping factor, typically set between 0 and 1.
    :param epsilon: Convergence criterion.
    :param max_iterations: Maximum number of iterations.
    :return: A dictionary where keys are page IDs and values are their PageRank scores.
    """

    # Initialize PageRank scores
    num_nodes = len(graph)
    pagerank_scores = {node: 1.0 / num_nodes for node in graph}

    for _ in range(max_iterations):
        new_pagerank_scores = {}
        max_diff = 0

        for node in graph:
            new_pagerank = (1 - damping_factor) / num_nodes

            for referring_page, links in graph.items():
                if node in links:
                    num_outlinks = len(links)
                    new_pagerank += damping_factor * pagerank_scores[referring_page] / num_outlinks

            new_pagerank_scores[node] = new_pagerank
            
            # Calculate convergence (from second half of image)
            diff = abs(new_pagerank - pagerank_scores[node])
            max_diff = max(max_diff, diff)

        pagerank_scores = new_pagerank_scores

        if max_diff < epsilon:
            break

    return pagerank_scores
# Create a small web graph
web_graph = {
    'A': ['B', 'C'],
    'B': ['C'],
    'C': ['A']
}

# Compute PageRank scores
pagerank_scores = pagerank(web_graph)

# Analyze the results
sorted_scores = sorted(pagerank_scores.items(), key=lambda x: x[1], reverse=True)
print("PageRank scores:")
for node, score in sorted_scores:
    print(f"{node}: {score}")