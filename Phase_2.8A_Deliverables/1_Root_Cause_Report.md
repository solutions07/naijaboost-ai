# Root Cause Report
**Issue**: CSS source code rendering as page text on the live dashboard.
**Root Cause 1**: The `templates/components/base/ai_dashboard_styles.html` file contained a premature `</style>` closing tag on line 578. All CSS from line 580 onwards (Phase 2.3 Conversational UI styles) was exposed as raw text in the HTML body because it sat outside the style tags.
**Root Cause 2**: The `enterprise_components.css` file was included using a `<link rel="stylesheet" href="...">` tag, which returns a 404 since it's located inside the `templates/` folder rather than the `static/` folder.