---
title: Incidents from the field
permalink: /incidents/
layout: page
eyebrow: "// IN THE WILD"
---

Public cases that match the failures in this series. Each links to its source. Demonstrations, rulings and vendor reports are labeled, because they are different kinds of evidence. Matching a case to a failure is our own reading.

{% for f in site.data.failures %}
{%- assign hits = site.data.incidents | where: "failure", f.num -%}
{%- if hits.size > 0 %}
<h2>{{ f.num }}. {{ f.title }}</h2>
<ul>
{%- for i in hits -%}
{% include incident.html i=i %}
{%- endfor -%}
</ul>
<p><a href="{{ '/failures/' | append: f.slug | append: '/' | relative_url }}">Read the lesson and run the code</a></p>
{%- endif %}
{% endfor %}

## Credit

We find candidates in [{{ site.data.upstream.name }}](https://github.com/{{ site.data.upstream.repo }}) by {{ site.data.upstream.maintainer }}, licensed {{ site.data.upstream.license }}. The summaries here are our own. Last reviewed {{ site.data.upstream.reviewed }} at commit `{{ site.data.upstream.commit | slice: 0, 7 }}`.
