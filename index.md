---
layout: default
title: "Control Convergence"
---

{% capture whitepaper %}
{% include_relative WHITEPAPER.md %}
{% endcapture %}
{{ whitepaper | markdownify | rellinks }}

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
