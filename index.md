---
layout: default
title: Open Cybersecurity Control Convergence Architecture
---

# Control Convergence

An open, vendor-neutral cybersecurity reference architecture for turning
fragmented signals across code, cloud, endpoint, and AI into fixes teams
can own and verify.

{% include_relative WHITEPAPER.md %}

<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@12/dist/mermaid.esm.min.mjs';

  mermaid.initialize({ startOnLoad: false, securityLevel: 'strict' });

  const diagrams = Array.from(
    document.querySelectorAll('pre > code.language-mermaid'),
    (code) => {
      const diagram = document.createElement('pre');
      diagram.className = 'mermaid';
      diagram.textContent = code.textContent;
      const wrapper = code.closest('.highlighter-rouge') || code.parentElement;
      wrapper.replaceWith(diagram);
      return diagram;
    }
  );

  if (diagrams.length) {
    await mermaid.run({ nodes: diagrams });
  }
</script>
