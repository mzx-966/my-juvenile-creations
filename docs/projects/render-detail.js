function renderDetail() {
  const project = PROJECT_DETAIL;
  document.querySelector("#project-title").textContent = project.title;
  document.querySelector("#project-category").textContent = project.category;
  document.querySelector("#project-date").textContent = project.date;
  document.querySelector("#project-summary").textContent = project.summary;
  const grid = document.querySelector("#media-grid");
  if (!project.media.length) {
    const empty = document.createElement("div");
    empty.className = "media-empty";
    empty.textContent = "图片与视频素材待添加。将素材放入 media 文件夹，再编辑 project.js。";
    grid.append(empty);
  }
  for (const item of project.media) {
    const figure = document.createElement("figure");
    figure.className = "media-item";
    const media = document.createElement(item.type === "video" ? "video" : "img");
    media.src = item.src;
    if (item.type === "video") media.controls = true;
    else media.alt = item.caption || project.title;
    figure.append(media);
    if (item.caption) {
      const caption = document.createElement("figcaption");
      caption.textContent = item.caption;
      figure.append(caption);
    }
    grid.append(figure);
  }
  renderInlineMarkdown("#markdown-content", project.offlineMarkdown);
  renderInlineMarkdown("#reflection", project.offlineReflection);
}

function renderMarkdownText(markdown) {
  const escapeHtml = value => value.replace(/[&<>"']/g, character => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;"
  })[character]);
  const inline = value => escapeHtml(value)
    .replace(/\x60([^\x60]+)\x60/g, "<code>$1</code>")
    .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
    .replace(/\*([^*]+)\*/g, "<em>$1</em>")
    .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>');
  const lines = markdown.replace(/\r/g, "").split("\n");
  const output = [];
  let paragraph = [];
  let listType = "";
  const flushParagraph = () => {
    if (paragraph.length) output.push("<p>" + inline(paragraph.join(" ")) + "</p>");
    paragraph = [];
  };
  const closeList = () => {
    if (listType) output.push("</" + listType + ">");
    listType = "";
  };
  for (const line of lines) {
    const heading = line.match(/^(#{1,6})\s+(.+)$/);
    const bullet = line.match(/^\s*[-*+]\s+(.+)$/);
    const numbered = line.match(/^\s*\d+\.\s+(.+)$/);
    const quote = line.match(/^>\s?(.*)$/);
    if (!line.trim()) { flushParagraph(); closeList(); continue; }
    if (heading) { flushParagraph(); closeList(); const level=heading[1].length; output.push("<h"+level+">"+inline(heading[2])+"</h"+level+">"); continue; }
    if (bullet || numbered) {
      flushParagraph(); const nextType=bullet?"ul":"ol";
      if(listType!==nextType){closeList();listType=nextType;output.push("<"+listType+">");}
      output.push("<li>"+inline((bullet||numbered)[1])+"</li>");continue;
    }
    if (quote) { flushParagraph(); closeList(); output.push("<blockquote>"+inline(quote[1])+"</blockquote>"); continue; }
    closeList(); paragraph.push(line.trim());
  }
  flushParagraph(); closeList();
  return output.join("\n");
}

function renderInlineMarkdown(selector, markdown) {
  const content = document.querySelector(selector);
  if (markdown.trim()) content.innerHTML = renderMarkdownText(markdown);
}

renderDetail();
