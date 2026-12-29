(function () {
  const pageTitle = document.querySelector("#page-title");
  const subtitle = document.querySelector("#page-subtitle");
  const tags = document.querySelector("#page-tags");
  const intro = document.querySelector("#page-intro");
  const count = document.querySelector("#project-count");
  const sortButton = document.querySelector("#sort-button");
  const timeline = document.querySelector("#project-timeline");
  let ascending = PROJECT.sort !== "desc";

  pageTitle.textContent = PROJECT.title;
  subtitle.textContent = PROJECT.subtitle;
  intro.textContent = PROJECT.intro;
  for (const tag of PROJECT.tags) {
    const item = document.createElement("span");
    item.textContent = tag;
    tags.append(item);
  }

  function renderProjects() {
    const projects = [...PROJECTS].sort((a, b) => {
      if (!a.date || !b.date) return Number(Boolean(b.date)) - Number(Boolean(a.date));
      const difference = new Date(a.date) - new Date(b.date);
      return ascending ? difference : -difference;
    });
    count.textContent = `共 ${projects.length} 个项目 · 按日期${ascending ? "正序" : "倒序"}`;
    sortButton.textContent = ascending ? "切换为倒序（最新在前）" : "切换为正序（最早在前）";
    timeline.replaceChildren();

    for (const project of projects) {
      const entry = document.createElement("article");
      entry.className = "entry";
      entry.id = project.path.split("/").at(-2);
      const date = document.createElement("p");
      date.className = "date";
      date.textContent = project.date ? project.date.slice(0, 4) : "日期待补充";
      const label = document.createElement("span");
      label.className = "date-label";
      label.textContent = project.label;
      date.append(label);

      const card = document.createElement("div");
      card.className = "project-card";
      const content = document.createElement("div");
      content.className = "project-content";
      const category = document.createElement("p");
      category.className = "category";
      category.textContent = project.category;
      const heading = document.createElement("h2");
      heading.textContent = project.title;
      const description = document.createElement("p");
      description.className = "description";
      description.textContent = project.text;
      const link = document.createElement("a");
      link.className = "project-link";
      link.href = project.path;
      link.textContent = "查看项目详情 ↗";
      content.append(category, heading, description, link);

      const thumbnail = document.createElement("div");
      thumbnail.className = "thumbnail";
      if (project.thumbnail) {
        const image = document.createElement("img");
        image.src = project.thumbnail;
        image.alt = `${project.title} 缩略图`;
        image.loading = "lazy";
        thumbnail.append(image);
      } else {
        thumbnail.textContent = "缩略图待添加";
      }
      card.append(content, thumbnail);
      entry.append(date, card);
      timeline.append(entry);
    }
  }

  sortButton.addEventListener("click", () => {
    ascending = !ascending;
    renderProjects();
  });

  renderProjects();
})();

