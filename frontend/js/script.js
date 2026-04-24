const toolCards = document.getElementById("toolCards");
const dashboardToolList = document.getElementById("dashboardToolList");
const statusLine = document.getElementById("statusLine");
const outputPanel = document.getElementById("outputPanel");
const historyList = document.getElementById("historyList");
const loader = document.getElementById("loading");
const dbStatusText = document.getElementById("dbStatusText");
const dbStatusHint = document.getElementById("dbStatusHint");
const historyCount = document.getElementById("historyCount");
const evidenceCount = document.getElementById("evidenceCount");
const toolRunCount = document.getElementById("toolRunCount");
const latestMode = document.getElementById("latestMode");
const latestRunTime = document.getElementById("latestRunTime");
const linkedAccountEmail = document.getElementById("linkedAccountEmail");
const linkedAccountHint = document.getElementById("linkedAccountHint");
const dashboardFileInput = document.getElementById("fileInput");
const analysisTypeSelect = document.getElementById("analysisType");
const outputEmail = document.getElementById("outputEmail");
const runAnalysisButton = document.getElementById("runAnalysisButton");
const sendToEmailButton = document.getElementById("sendToEmailButton");
const refreshToolsButton = document.getElementById("refreshToolsButton");
const emailDeliveryStatus = document.getElementById("emailDeliveryStatus");
const analysisPresetButtons = document.querySelectorAll("[data-analysis-preset]");
const dashboardJumpButtons = document.querySelectorAll("[data-dashboard-jump]");
const selectedFileLabel = document.getElementById("selectedFileLabel");
const selectedFileMeta = document.getElementById("selectedFileMeta");
const selectedProfileLabel = document.getElementById("selectedProfileLabel");
const selectedProfileHint = document.getElementById("selectedProfileHint");
const selectedEmailLabel = document.getElementById("selectedEmailLabel");
const selectedEmailHint = document.getElementById("selectedEmailHint");
const runReadinessLabel = document.getElementById("runReadinessLabel");
const runReadinessHint = document.getElementById("runReadinessHint");
const dashboardRefreshTime = document.getElementById("dashboardRefreshTime");
const dashboardProgressPanel = document.getElementById("dashboardProgressPanel");
const dashboardProgressTitle = document.getElementById("dashboardProgressTitle");
const dashboardProgressMessage = document.getElementById("dashboardProgressMessage");
const dashboardProgressSteps = document.getElementById("dashboardProgressSteps");
const dashboardProgressStatus = document.getElementById("dashboardProgressStatus");
const dashboardOverallProgressRing = document.getElementById("dashboardOverallProgressRing");
const dashboardOverallProgressValue = document.getElementById("dashboardOverallProgressValue");
const dashboardEvidenceRing = document.getElementById("dashboardEvidenceRing");
const dashboardEvidenceValue = document.getElementById("dashboardEvidenceValue");
const dashboardEvidenceStatus = document.getElementById("dashboardEvidenceStatus");
const dashboardEvidenceNote = document.getElementById("dashboardEvidenceNote");
const dashboardRunRing = document.getElementById("dashboardRunRing");
const dashboardRunValue = document.getElementById("dashboardRunValue");
const dashboardRunStatus = document.getElementById("dashboardRunStatus");
const dashboardRunNote = document.getElementById("dashboardRunNote");
const dashboardFindingsRing = document.getElementById("dashboardFindingsRing");
const dashboardFindingsValue = document.getElementById("dashboardFindingsValue");
const dashboardFindingsStatus = document.getElementById("dashboardFindingsStatus");
const dashboardFindingsNote = document.getElementById("dashboardFindingsNote");
const dashboardDeliveryRing = document.getElementById("dashboardDeliveryRing");
const dashboardDeliveryValue = document.getElementById("dashboardDeliveryValue");
const dashboardDeliveryStatus = document.getElementById("dashboardDeliveryStatus");
const dashboardDeliveryEmail = document.getElementById("dashboardDeliveryEmail");
const dashboardDeliveryNote = document.getElementById("dashboardDeliveryNote");
const resultViewTabs = document.querySelectorAll("[data-result-view]");
const resultViewPanels = document.querySelectorAll("[data-result-panel]");
const contactStatus = document.getElementById("contactStatus");
const externalToolOutput = document.getElementById("externalToolOutput");
const internalToolOutput = document.getElementById("internalToolOutput");
const evidenceList = document.getElementById("evidenceList");
const labsGrid = document.getElementById("labsGrid");
const workbenchRoot = document.getElementById("toolWorkbench");
const workbenchEyebrow = document.getElementById("workbenchEyebrow");
const workbenchTitle = document.getElementById("workbenchTitle");
const workbenchHeadline = document.getElementById("workbenchHeadline");
const workbenchDescription = document.getElementById("workbenchDescription");
const workbenchEngine = document.getElementById("workbenchEngine");
const workbenchToolStatus = document.getElementById("workbenchToolStatus");
const workbenchToolHint = document.getElementById("workbenchToolHint");
const workbenchFormatCount = document.getElementById("workbenchFormatCount");
const workbenchEvidenceCount = document.getElementById("workbenchEvidenceCount");
const workbenchActionTitle = document.getElementById("workbenchActionTitle");
const workbenchLaunchPanel = document.getElementById("workbenchLaunchPanel");
const workbenchLaunchTitle = document.getElementById("workbenchLaunchTitle");
const workbenchLaunchCopy = document.getElementById("workbenchLaunchCopy");
const workbenchLaunchButton = document.getElementById("workbenchLaunchButton");
const workbenchLaunchStatus = document.getElementById("workbenchLaunchStatus");
const workbenchFormats = document.getElementById("workbenchFormats");
const workbenchFileTrigger = document.getElementById("workbenchFileTrigger");
const workbenchFileName = document.getElementById("workbenchFileName");
const workbenchFileHint = document.getElementById("workbenchFileHint");
const workbenchFormatToggle = document.getElementById("workbenchFormatToggle");
const workbenchFormatToggleCount = document.getElementById("workbenchFormatToggleCount");
const workbenchFormatsPanel = document.getElementById("workbenchFormatsPanel");
const toolFileInput = document.getElementById("toolFileInput");
const workbenchSourceInput = document.getElementById("workbenchSourceInput");
const workbenchEvidenceSelect = document.getElementById("workbenchEvidenceSelect");
const workbenchStoredEvidenceGroup = document.getElementById("workbenchStoredEvidenceGroup");
const workbenchInlineOutputActions = document.getElementById("workbenchInlineOutputActions");
const workbenchPrimaryButton = document.getElementById("workbenchPrimaryButton");
const workbenchSecondaryButton = document.getElementById("workbenchSecondaryButton");
const workbenchWorkspaceButton = document.getElementById("workbenchWorkspaceButton");
const workbenchStatus = document.getElementById("workbenchStatus");
const workbenchSummarySection = document.getElementById("workbenchSummarySection");
const workbenchSummaryGrid = document.getElementById("workbenchSummaryGrid");
const workbenchOutputActionsSection = document.getElementById("workbenchOutputActionsSection");
const workbenchOutputControls = document.getElementById("workbenchOutputControls");
const workbenchPrimaryOutputPanel = document.getElementById("workbenchPrimaryOutputPanel");
const workbenchPrimaryOutput = document.getElementById("workbenchPrimaryOutput");
const workbenchSecondaryOutputPanel = document.getElementById("workbenchSecondaryOutputPanel");
const workbenchSecondaryOutput = document.getElementById("workbenchSecondaryOutput");
const workbenchLogSection = document.getElementById("workbenchLogSection");
const workbenchLogOutput = document.getElementById("workbenchLogOutput");
const workbenchLogTag = document.getElementById("workbenchLogTag");
const workbenchLogTitle = document.getElementById("workbenchLogTitle");
const workbenchHistorySection = document.getElementById("workbenchHistorySection");
const workbenchHistoryTag = document.getElementById("workbenchHistoryTag");
const workbenchHistoryTitle = document.getElementById("workbenchHistoryTitle");
const workbenchRecentLogs = document.getElementById("workbenchRecentLogs");
const workbenchDisplayOutputButton = document.getElementById("workbenchDisplayOutputButton");
const workbenchSaveOutputButton = document.getElementById("workbenchSaveOutputButton");
const workbenchRefreshOutputButton = document.getElementById("workbenchRefreshOutputButton");
const workbenchOutputActionStatus = document.getElementById("workbenchOutputActionStatus");
const loginForm = document.getElementById("loginForm");
const loginUsername = document.getElementById("loginUsername");
const loginPassword = document.getElementById("loginPassword");
const loginStatus = document.getElementById("loginStatus");
const registerForm = document.getElementById("registerForm");
const registerDisplayName = document.getElementById("registerDisplayName");
const registerEmail = document.getElementById("registerEmail");
const registerPassword = document.getElementById("registerPassword");
const registerStatus = document.getElementById("registerStatus");
const ownerResetForm = document.getElementById("ownerResetForm");
const ownerResetEmail = document.getElementById("ownerResetEmail");
const ownerResetPassword = document.getElementById("ownerResetPassword");
const ownerResetStatus = document.getElementById("ownerResetStatus");
let currentAuthState = { authenticated: false };
let activeWorkbenchProfile = null;
let activeWorkbenchLog = [];
let activeWorkbenchEvidenceRecords = [];
let activeWorkbenchResult = null;
let workbenchOutputVisible = false;
let dashboardRunState = { mode: "idle", message: "", context: "analysis" };
let latestDashboardResult = null;
let latestDashboardDatabaseStatus = null;
let dashboardDeliveryState = { status: "idle", message: "" };
const DASHBOARD_ANALYSIS_PRESETS = {
  general: {
    label: "General Sweep",
    hint: "Broad triage across the available evidence signals.",
  },
  network: {
    label: "Network Focus",
    hint: "Surface sessions, packet artifacts, and traffic anomalies.",
  },
  disk: {
    label: "Disk Review",
    hint: "Inspect storage artifacts, files, and image structure.",
  },
  memory: {
    label: "Memory Review",
    hint: "Inspect RAM-oriented findings and volatile activity.",
  },
  log: {
    label: "Log Timeline",
    hint: "Trace events, keywords, and investigative chronology.",
  },
};
const PAGE_ROUTE_ALIASES = {
  "/index.html": "/",
  "/login.html": "/login",
  "/register.html": "/register",
  "/owner-reset.html": "/owner-reset",
  "/dashboard.html": "/dashboard",
  "/services.html": "/services",
  "/about.html": "/about",
  "/contact.html": "/contact",
  "/labs.html": "/labs",
  "/workbench.html": "/workbench",
};
const PAGE_LINK_DETAILS = {
  "/": {
    label: "Home",
    description: "Return to the platform overview and live tool status cards.",
  },
  "/services": {
    label: "Services",
    description: "Review supported analysis workflows and investigation capabilities.",
  },
  "/about": {
    label: "About",
    description: "Understand the platform architecture, scope, and investigation flow.",
  },
  "/contact": {
    label: "Contact",
    description: "Send project questions or case-related messages linked to your account.",
  },
  "/dashboard": {
    label: "Dashboard",
    description: "Run analysis jobs, inspect evidence, and review recent activity.",
  },
  "/labs": {
    label: "Tools",
    description: "Open the dedicated workbench pages for each forensic tool.",
  },
  "/login": {
    label: "Login",
    description: "Sign in and unlock the protected dashboard, labs, and workbenches.",
  },
  "/register": {
    label: "Create Account",
    description: "Register a personal investigator account for the protected workspace.",
  },
  "/owner-reset": {
    label: "Owner Recovery",
    description: "Reset the owner account locally on this machine when needed.",
  },
};
const PAGE_BRIDGE_MAP = {
  "/": ["/services", "/labs", "/about", "/contact"],
  "/services": ["/labs", "/dashboard", "/about", "/contact"],
  "/about": ["/services", "/labs", "/dashboard", "/contact"],
  "/contact": ["/services", "/dashboard", "/labs", "/about"],
  "/dashboard": ["/labs", "/services", "/contact", "/about"],
  "/labs": ["/dashboard", "/services", "/contact", "/about"],
  "/workbench": ["/labs", "/dashboard", "/contact", "/services"],
  "/login": ["/register", "/owner-reset", "/services", "/about"],
  "/register": ["/login", "/owner-reset", "/services", "/contact"],
  "/owner-reset": ["/login", "/register", "/services", "/contact"],
};

function normalizeRoutePath(pathname = "/") {
  if (!pathname) {
    return "/";
  }

  const trimmedPath = pathname.length > 1 ? pathname.replace(/\/+$/, "") : pathname;
  if (PAGE_ROUTE_ALIASES[trimmedPath]) {
    return PAGE_ROUTE_ALIASES[trimmedPath];
  }
  if (trimmedPath.startsWith("/workbench/")) {
    return "/workbench";
  }
  return trimmedPath || "/";
}

function closeResponsiveNavigation(header) {
  if (!header) {
    return;
  }

  header.classList.remove("is-nav-open");
  const toggle = header.querySelector(".nav-toggle");
  if (toggle) {
    toggle.setAttribute("aria-expanded", "false");
  }
}

// Build the mobile navigation toggle once so the shared header stays responsive on every page.
function initializeResponsiveNavigation() {
  const headers = document.querySelectorAll(".site-header");
  if (!headers.length) {
    return;
  }

  headers.forEach((header, index) => {
    if (header.dataset.navInitialized === "true") {
      return;
    }

    const nav = header.querySelector(".topnav, .topnav-balanced");
    if (!nav) {
      return;
    }

    header.dataset.navInitialized = "true";
    nav.id = nav.id || `site-nav-${index + 1}`;

    const toggleButton = document.createElement("button");
    toggleButton.type = "button";
    toggleButton.className = "nav-toggle";
    toggleButton.setAttribute("aria-expanded", "false");
    toggleButton.setAttribute("aria-controls", nav.id);
    toggleButton.setAttribute("aria-label", "Toggle navigation");
    toggleButton.innerHTML = "<span></span><span></span><span></span>";

    header.insertBefore(toggleButton, nav);

    toggleButton.addEventListener("click", () => {
      const isOpen = header.classList.toggle("is-nav-open");
      toggleButton.setAttribute("aria-expanded", isOpen ? "true" : "false");
    });

    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => closeResponsiveNavigation(header));
    });

    header.querySelector(".nav-cta")?.addEventListener("click", () => closeResponsiveNavigation(header));
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 860) {
      headers.forEach((header) => closeResponsiveNavigation(header));
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      headers.forEach((header) => closeResponsiveNavigation(header));
    }
  });
}

function setMessageState(element, tone = "neutral", hidden = false) {
  if (!element) {
    return;
  }

  element.hidden = Boolean(hidden);
  element.classList.remove("is-neutral", "is-success", "is-warn", "is-error");
  if (!hidden) {
    element.classList.add(`is-${tone}`);
  }
}

function setLoaderVisibility(isVisible) {
  if (!loader) {
    return;
  }

  loader.hidden = !isVisible;
  setMessageState(loader, "neutral", !isVisible);
}

function setElementVisibility(element, isVisible) {
  if (!element) {
    return;
  }

  element.hidden = !isVisible;
  element.disabled = !isVisible;
}

function updateNavigationState() {
  const currentPath = normalizeRoutePath(window.location.pathname);

  document.querySelectorAll(".topnav").forEach((nav) => {
    nav.querySelectorAll("a:not([data-auth-link])").forEach((link) => {
      const href = normalizeRoutePath(link.getAttribute("href") || "");
      const isActive = href === currentPath || (currentPath === "/workbench" && href === "/labs");
      link.classList.toggle("active", isActive);
    });
  });
}

function getPageBridgeItems() {
  const currentPath = normalizeRoutePath(window.location.pathname);
  const pageTargets = PAGE_BRIDGE_MAP[currentPath] || ["/services", "/labs", "/dashboard", "/contact"];
  return pageTargets
    .filter((target) => target !== currentPath)
    .map((target) => ({
      href: target,
      ...PAGE_LINK_DETAILS[target],
    }))
    .filter((item) => item.href && item.label);
}

function ensurePlatformBridge(authState = currentAuthState) {
  document.querySelectorAll("[data-platform-bridge]").forEach((section) => section.remove());
}

function ensureSiteFooter(authState = currentAuthState) {
  document.querySelectorAll("[data-site-footer]").forEach((footer) => footer.remove());
}

function syncSharedChrome(authState = currentAuthState) {
  updateNavigationState();
  ensurePlatformBridge(authState);
  ensureSiteFooter(authState);
}

function setStatus(message, isError = false) {
  if (!statusLine) {
    return;
  }

  statusLine.textContent = message;
  setMessageState(statusLine, isError ? "error" : "neutral");
}

function setLoginStatus(message, isError = false) {
  if (!loginStatus) {
    return;
  }

  loginStatus.textContent = message;
  setMessageState(loginStatus, isError ? "error" : "neutral");
}

function setRegisterStatus(message, isError = false) {
  if (!registerStatus) {
    return;
  }

  registerStatus.textContent = message;
  setMessageState(registerStatus, isError ? "error" : "neutral");
}

function setOwnerResetStatus(message, isError = false) {
  if (!ownerResetStatus) {
    return;
  }

  ownerResetStatus.textContent = message;
  setMessageState(ownerResetStatus, isError ? "error" : "neutral");
}

function setEmailDeliveryStatus(message, isError = false, status = null) {
  dashboardDeliveryState = {
    status: message ? String(status || (isError ? "error" : "sent")).trim().toLowerCase() : "idle",
    message: message || "",
  };

  if (!emailDeliveryStatus) {
    renderDashboardProgress(latestDashboardResult);
    return;
  }

  if (!message) {
    emailDeliveryStatus.textContent = "";
    setMessageState(emailDeliveryStatus, "neutral", true);
    renderDashboardProgress(latestDashboardResult);
    return;
  }

  emailDeliveryStatus.textContent = message;
  setMessageState(
    emailDeliveryStatus,
    isError ? "error" : ["running", "sending"].includes(dashboardDeliveryState.status) ? "warn" : "success",
  );
  renderDashboardProgress(latestDashboardResult);
}

function clearEmailDeliveryStatus() {
  setEmailDeliveryStatus("", false, "idle");
}

function getLoginNextPath() {
  const nextPath = new URLSearchParams(window.location.search).get("next") || "/dashboard";
  if (!nextPath.startsWith("/") || nextPath.startsWith("//")) {
    return "/dashboard";
  }
  return nextPath;
}

function ensureAuthLinks() {
  document.querySelectorAll(".topnav [data-auth-link]").forEach((link) => link.remove());
  document.querySelectorAll(".nav-cta").forEach((link) => {
    link.setAttribute("data-auth-link", "true");
  });
}

async function logoutSession() {
  try {
    await fetch("/api/auth/logout", { method: "POST" });
  } finally {
    window.location.href = "/login";
  }
}

function updateAuthLinks(authState = {}) {
  ensureAuthLinks();
  updateLinkedAccountCard(authState);

  document.querySelectorAll("[data-auth-link]").forEach((link) => {
    if (authState.authenticated) {
      link.textContent = "Logout";
      link.href = "#";
      link.title = authState.username ? `Signed in as ${authState.username}` : "Logout";
      link.onclick = (event) => {
        event.preventDefault();
        void logoutSession();
      };
      link.classList.remove("active");
      return;
    }

    link.textContent = "Login";
    link.href = "/login";
    link.title = "Login";
    link.onclick = null;
    link.classList.toggle(
      "active",
      ["/login", "/register", "/owner-reset"].includes(normalizeRoutePath(window.location.pathname)),
    );
  });

  syncSharedChrome(authState);
  updateDashboardSnapshot();
}

function updateLinkedAccountCard(authState = {}) {
  if (linkedAccountEmail) {
    linkedAccountEmail.textContent = authState.email || "Not signed in";
  }

  if (linkedAccountHint) {
    if (!authState.email) {
      linkedAccountHint.textContent = "Sign in to view activity grouped by email.";
      return;
    }

    linkedAccountHint.textContent = authState.is_owner
      ? "Owner account detected. Data on this dashboard is grouped by email."
      : "This dashboard now loads records linked to your signed-in email.";
  }
}

async function loadAuthState() {
  ensureAuthLinks();

  try {
    const response = await fetch("/api/auth/status");
    if (!response.ok) {
      throw new Error("Could not load authentication state");
    }

    const data = await response.json();
    currentAuthState = data;
    updateAuthLinks(data);

    const contactEmailInput = document.getElementById("email");
    if (contactEmailInput) {
      if (data.email) {
        contactEmailInput.value = data.email;
        contactEmailInput.readOnly = true;
        contactEmailInput.title = "Linked to your signed-in account email";
      } else {
        contactEmailInput.readOnly = false;
        contactEmailInput.title = "";
      }
    }

    if (outputEmail) {
      if (data.email && !outputEmail.value) {
        outputEmail.value = data.email;
      }
      outputEmail.title = data.email
        ? "Outputs will be delivered to this email by default"
        : "";
    }

    clearEmailDeliveryStatus();
    updateDashboardSnapshot();

    if ((loginForm || registerForm || ownerResetForm) && data.authenticated) {
      window.location.href = getLoginNextPath();
    }

    return data;
  } catch (error) {
    currentAuthState = { authenticated: false };
    updateAuthLinks({ authenticated: false });
    updateDashboardSnapshot();
    return { authenticated: false };
  }
}

async function submitLoginForm(event) {
  event.preventDefault();

  const email = loginUsername?.value?.trim();
  const password = loginPassword?.value || "";
  if (!email || !password) {
    setLoginStatus("Enter both email and password.", true);
    return;
  }

  setLoginStatus("Signing in...");

  try {
    const response = await fetch("/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email,
        password,
        next_path: getLoginNextPath(),
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Login failed");
    }

    setLoginStatus("Authentication successful.");
    window.location.href = data.redirect_to || "/dashboard";
  } catch (error) {
    setLoginStatus(error.message, true);
  }
}

async function submitRegisterForm(event) {
  event.preventDefault();

  const displayName = registerDisplayName?.value?.trim() || "";
  const email = registerEmail?.value?.trim();
  const password = registerPassword?.value || "";

  if (!email || !password) {
    setRegisterStatus("Enter an email address and password.", true);
    return;
  }

  if (password.length < 8) {
    setRegisterStatus("Password must be at least 8 characters long.", true);
    return;
  }

  setRegisterStatus("Creating account...");

  try {
    const response = await fetch("/api/auth/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        display_name: displayName || null,
        email,
        password,
        next_path: getLoginNextPath(),
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Account creation failed");
    }

    setRegisterStatus("Account created. Redirecting...");
    window.location.href = data.redirect_to || "/dashboard";
  } catch (error) {
    setRegisterStatus(error.message, true);
  }
}

async function submitOwnerResetForm(event) {
  event.preventDefault();

  const email = ownerResetEmail?.value?.trim();
  const password = ownerResetPassword?.value || "";

  if (!email || !password) {
    setOwnerResetStatus("Enter the owner email and a new password.", true);
    return;
  }

  if (password.length < 8) {
    setOwnerResetStatus("Password must be at least 8 characters long.", true);
    return;
  }

  setOwnerResetStatus("Resetting owner access...");

  try {
    const response = await fetch("/api/auth/reset-owner-password", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email,
        password,
        next_path: getLoginNextPath(),
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Owner recovery failed");
    }

    setOwnerResetStatus("Owner access restored. Redirecting...");
    window.location.href = data.redirect_to || "/dashboard";
  } catch (error) {
    setOwnerResetStatus(error.message, true);
  }
}

function formatToolMeta(tool) {
  const shortPath = tool.path
    ? String(tool.path).split(/[\\/]/).filter(Boolean).pop()
    : "";

  if (tool.available) {
    return tool.hint || (shortPath ? `Detected: ${shortPath}` : tool.description || "Available");
  }

  return tool.hint || tool.description || "Not available";
}

function formatTimestamp(timestamp) {
  if (!timestamp) {
    return "No timestamp";
  }

  const parsed = new Date(timestamp);
  if (Number.isNaN(parsed.getTime())) {
    return timestamp;
  }

  return parsed.toLocaleString();
}

function formatBytes(value) {
  const bytes = Number(value || 0);
  if (!Number.isFinite(bytes) || bytes <= 0) {
    return "0 B";
  }

  const units = ["B", "KB", "MB", "GB", "TB"];
  let size = bytes;
  let unitIndex = 0;

  while (size >= 1024 && unitIndex < units.length - 1) {
    size /= 1024;
    unitIndex += 1;
  }

  const precision = unitIndex === 0 ? 0 : size >= 10 ? 1 : 2;
  return `${size.toFixed(precision)} ${units[unitIndex]}`;
}

function getDashboardProfileDetails(value = analysisTypeSelect?.value) {
  const key = String(value || "general").trim().toLowerCase();
  return (
    DASHBOARD_ANALYSIS_PRESETS[key] || {
      label: humanizeLabel(key || "general", "General Sweep"),
      hint: "Broad triage across the available evidence signals.",
    }
  );
}

function setDashboardRunState(mode = "idle", message = "", context = "analysis") {
  dashboardRunState = { mode, message, context };
  updateDashboardSnapshot();
}

function setDashboardActionBusy(button, isBusy) {
  if (!button) {
    return;
  }

  button.classList.toggle("is-busy", isBusy);
  button.disabled = isBusy;
  button.setAttribute("aria-busy", isBusy ? "true" : "false");
}

function syncAnalysisPresetButtons() {
  if (!analysisPresetButtons.length) {
    return;
  }

  const selectedValue = analysisTypeSelect?.value || "general";
  analysisPresetButtons.forEach((button) => {
    const isActive = button.dataset.analysisPreset === selectedValue;
    button.classList.toggle("active", isActive);
    button.setAttribute("aria-pressed", isActive ? "true" : "false");
  });
}

function setResultView(view = "raw") {
  if (!resultViewTabs.length || !resultViewPanels.length) {
    return;
  }

  resultViewTabs.forEach((tab) => {
    tab.classList.toggle("active", tab.dataset.resultView === view);
  });

  resultViewPanels.forEach((panel) => {
    panel.classList.toggle("active", panel.dataset.resultPanel === view);
  });
}

function escapeHtml(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function hasDashboardAnalysisResult(result) {
  if (!result || typeof result !== "object") {
    return false;
  }

  return Boolean(
    result.file ||
    result.tool_execution ||
    result.internal_analysis ||
    result.content_scan ||
    (Array.isArray(result.summary) && result.summary.length),
  );
}

function mapProgressToneToBadge(tone = "idle") {
  if (tone === "danger") {
    return "error";
  }
  if (tone === "warn") {
    return "running";
  }
  if (tone === "success") {
    return "ready";
  }
  if (["cyan", "violet"].includes(tone)) {
    return "info";
  }
  return "idle";
}

function setProgressBadge(element, label, tone = "idle") {
  if (!element) {
    return;
  }

  element.textContent = label;
  element.className = `tool-badge ${mapProgressToneToBadge(tone)}`;
}

function setProgressRing(element, value, tone = "idle", animate = false, label = "Progress", valueText = "") {
  if (!element) {
    return 0;
  }

  const safeValue = Math.max(0, Math.min(100, Math.round(Number(value) || 0)));
  element.style.setProperty("--progress", safeValue);
  element.classList.remove(
    "tone-idle",
    "tone-cyan",
    "tone-violet",
    "tone-success",
    "tone-warn",
    "tone-danger",
    "is-animated",
  );
  element.classList.add(`tone-${tone}`);
  element.classList.toggle("is-animated", Boolean(animate));
  element.setAttribute("aria-label", valueText ? `${label}: ${valueText}` : `${label} ${safeValue} percent`);
  return safeValue;
}

function formatDashboardDeliveryMessage(message, recipientEmail = "") {
  const safeMessage = String(message || "").trim();
  if (!safeMessage) {
    return "";
  }

  const safeRecipientEmail = String(recipientEmail || "").trim();
  const trailingRecipient = safeRecipientEmail ? ` (${safeRecipientEmail})` : "";
  return trailingRecipient && safeMessage.endsWith(trailingRecipient)
    ? safeMessage.slice(0, -trailingRecipient.length).trim()
    : safeMessage;
}

function renderDashboardProgress(result = latestDashboardResult) {
  if (!dashboardProgressPanel) {
    return;
  }

  const selectedFile = dashboardFileInput?.files?.[0] || null;
  const profileDetails = getDashboardProfileDetails();
  const resultProfileDetails = hasDashboardAnalysisResult(result)
    ? getDashboardProfileDetails(result?.analysis_type || analysisTypeSelect?.value)
    : profileDetails;
  const hasResult = hasDashboardAnalysisResult(result);
  const recipientEmail =
    outputEmail?.value?.trim() ||
    result?.email_delivery?.recipient_email ||
    (outputEmail ? currentAuthState.email || "" : "");
  const resultFile = result?.file || {};
  const summaryEvents = Array.isArray(result?.summary) ? result.summary.filter(Boolean) : [];
  const suspiciousMatches = result?.content_scan?.matches?.length || 0;
  const externalStatus = String(result?.tool_execution?.status || "").trim().toLowerCase();
  const internalStatus = String(result?.internal_analysis?.status || "").trim().toLowerCase();
  const runContext = dashboardRunState.context || "analysis";
  const runMode = runContext === "analysis" ? dashboardRunState.mode : "idle";
  const runMessage = runContext === "analysis" ? dashboardRunState.message : "";
  const deliveryMode =
    dashboardDeliveryState.status && dashboardDeliveryState.status !== "idle"
      ? dashboardDeliveryState.status
      : String(result?.email_delivery?.status || "").trim().toLowerCase();
  const deliveryMessage = dashboardDeliveryState.message || result?.email_delivery?.message || "";
  const normalizedDeliveryMessage = formatDashboardDeliveryMessage(deliveryMessage, recipientEmail);

  const evidenceFileName = selectedFile?.name || resultFile.name || "No evidence selected";
  const evidenceFileMeta = selectedFile
    ? `${formatBytes(selectedFile.size)} | ${selectedFile.type || "Unknown MIME"}`
    : resultFile.size
      ? `${formatBytes(resultFile.size)} | ${formatFileTypeLabel(resultFile.type || "unknown")}`
      : "No evidence activity has been recorded yet.";

  const evidenceStep = {
    value: selectedFile || hasResult ? 100 : 0,
    tone: selectedFile || hasResult ? "cyan" : "idle",
    status: selectedFile || hasResult ? "Loaded" : "Waiting",
    note: selectedFile || hasResult
      ? `${evidenceFileName} is ready. ${evidenceFileMeta}`
      : "No evidence activity has been recorded yet.",
    complete: Boolean(selectedFile || hasResult),
    animate: false,
  };

  const runStep = {
    value: 0,
    tone: "idle",
    status: "Waiting",
    note: "No analysis run has been recorded yet.",
    complete: false,
    animate: false,
  };

  if (runMode === "running") {
    runStep.value = 72;
    runStep.tone = "warn";
    runStep.status = "Running";
    runStep.note = runMessage || `Analyzing ${evidenceFileName} with ${profileDetails.label}.`;
    runStep.animate = true;
  } else if (runMode === "error") {
    runStep.value = 100;
    runStep.tone = "danger";
    runStep.status = "Needs review";
    runStep.note = runMessage || "The latest analysis action needs attention.";
  } else if (hasResult) {
    const hasRunIssue = ["error", "failed"].includes(externalStatus) || ["error", "failed"].includes(internalStatus);
    const hasRunWarning =
      ["warning", "warn", "partial", "unavailable"].includes(externalStatus) ||
      ["warning", "warn", "partial", "unavailable"].includes(internalStatus);

    runStep.value = 100;
    runStep.tone = hasRunIssue ? "danger" : hasRunWarning ? "warn" : "success";
    runStep.status = hasRunIssue ? "Issue found" : hasRunWarning ? "Partial" : "Complete";
    runStep.note = hasRunIssue
      ? `Internal status: ${humanizeLabel(internalStatus || "unknown")}. External status: ${humanizeLabel(externalStatus || "unknown")}.`
      : `Latest run completed with ${resultProfileDetails.label}.`;
    runStep.complete = !hasRunIssue;
  }

  const findingsStep = {
    value: 0,
    tone: "idle",
    status: "Waiting",
    note: "No findings are available yet.",
    complete: false,
    animate: false,
  };

  if (runMode === "running") {
    findingsStep.value = 38;
    findingsStep.tone = "violet";
    findingsStep.status = "Building";
    findingsStep.note = "The dashboard is preparing the findings summary.";
    findingsStep.animate = true;
  } else if (runMode === "error") {
    findingsStep.value = 20;
    findingsStep.tone = "danger";
    findingsStep.status = "Blocked";
    findingsStep.note = "Resolve the run issue to generate findings.";
  } else if (hasResult && suspiciousMatches > 0) {
    findingsStep.value = 100;
    findingsStep.tone = "warn";
    findingsStep.status = "Flagged";
    findingsStep.note = `${suspiciousMatches} suspicious match${suspiciousMatches === 1 ? "" : "es"} found. ${summaryEvents[0] || "Review the summary output for details."}`;
    findingsStep.complete = true;
  } else if (hasResult && summaryEvents.length) {
    findingsStep.value = 100;
    findingsStep.tone = "success";
    findingsStep.status = "Ready";
    findingsStep.note = summaryEvents[0];
    findingsStep.complete = true;
  } else if (hasResult) {
    findingsStep.value = 82;
    findingsStep.tone = "cyan";
    findingsStep.status = "Prepared";
    findingsStep.note = "Tool outputs are available from the latest run.";
    findingsStep.complete = true;
  }

  const deliveryStep = {
    value: recipientEmail ? 35 : 0,
    tone: recipientEmail ? "violet" : "idle",
    status: recipientEmail ? "Configured" : "Missing",
    note: recipientEmail
      ? "Delivery email is saved for the next output bundle."
      : "No delivery activity has been recorded yet.",
    complete: false,
    animate: false,
  };

  if (["running", "sending"].includes(deliveryMode)) {
    deliveryStep.value = 72;
    deliveryStep.tone = "warn";
    deliveryStep.status = "Sending";
    deliveryStep.note = normalizedDeliveryMessage || "Sending the latest output bundle now.";
    deliveryStep.animate = true;
  } else if (["sent", "success"].includes(deliveryMode)) {
    deliveryStep.value = 100;
    deliveryStep.tone = "success";
    deliveryStep.status = "Sent";
    deliveryStep.note = normalizedDeliveryMessage || "Outputs were sent to the saved email address.";
    deliveryStep.complete = true;
  } else if (deliveryMode === "error") {
    deliveryStep.value = 100;
    deliveryStep.tone = "danger";
    deliveryStep.status = "Failed";
    deliveryStep.note = normalizedDeliveryMessage || "Email delivery failed.";
  } else if (deliveryMode === "not_configured") {
    deliveryStep.value = 78;
    deliveryStep.tone = "warn";
    deliveryStep.status = "Setup needed";
    deliveryStep.note = normalizedDeliveryMessage || "Configure email credentials before sending outputs.";
  } else if (recipientEmail && hasResult) {
    deliveryStep.value = 68;
    deliveryStep.tone = "cyan";
    deliveryStep.status = "Ready";
    deliveryStep.note = "Latest outputs are ready to send.";
  }

  const steps = [evidenceStep, runStep, findingsStep, deliveryStep];
  const completedSteps = steps.filter((step) => step.complete).length;
  const overallValue = Math.round(
    steps.reduce((total, step) => total + step.value, 0) / steps.length,
  );

  let overallTone = "idle";
  let overallStatusLabel = "Waiting";
  let overallTitle = "No workflow activity yet";
  let overallMessage = "This board will update when user progress data is available.";

  if (runMode === "running") {
    overallTone = "warn";
    overallStatusLabel = "In progress";
    overallTitle = "Analysis in progress";
    overallMessage = runMessage || `Processing ${evidenceFileName} with ${profileDetails.label}.`;
  } else if (["running", "sending"].includes(deliveryMode)) {
    overallTone = "warn";
    overallStatusLabel = "Sending";
    overallTitle = "Delivery in progress";
    overallMessage = normalizedDeliveryMessage || "Sending the latest outputs now.";
  } else if (runMode === "error" || deliveryMode === "error") {
    overallTone = "danger";
    overallStatusLabel = "Needs review";
    overallTitle = "Action required";
    overallMessage = runMode === "error"
      ? runStep.note
      : deliveryStep.note;
  } else if (completedSteps === 4) {
    overallTone = "success";
    overallStatusLabel = "Completed";
    overallTitle = "Workflow complete";
    overallMessage = `Evidence processed and outputs delivered for ${evidenceFileName}.`;
  } else if (hasResult) {
    overallTone = "cyan";
    overallStatusLabel = "Ready";
    overallTitle = "Analysis ready";
    overallMessage = `${resultProfileDetails.label} finished. ${findingsStep.note}`;
  } else if (evidenceStep.complete) {
    overallTone = "violet";
    overallStatusLabel = "Standby";
    overallTitle = "Ready to analyze";
    overallMessage = `Use ${profileDetails.label} to begin processing ${evidenceFileName}.`;
  }

  const overallRingText = runMode === "running"
    ? "Live"
    : ["running", "sending"].includes(deliveryMode)
      ? "Send"
      : runMode === "error" || deliveryMode === "error"
        ? "Review"
        : completedSteps === 4
          ? "Done"
          : hasResult
            ? "Ready"
            : evidenceStep.complete
              ? "Standby"
              : "Idle";
  const evidenceRingText = evidenceStep.complete ? "Ready" : "Idle";
  const runRingText = runMode === "running"
    ? "Live"
    : runMode === "error"
      ? "Issue"
      : hasResult
        ? runStep.status === "Issue found"
          ? "Issue"
          : runStep.status === "Partial"
            ? "Review"
            : "Done"
        : "Idle";
  const findingsRingText = runMode === "running"
    ? "Scan"
    : runMode === "error"
      ? "Hold"
      : hasResult && suspiciousMatches > 0
        ? suspiciousMatches > 99
          ? "99+"
          : String(suspiciousMatches)
        : hasResult
          ? "Clear"
          : "Idle";
  const deliveryRingText = ["running", "sending"].includes(deliveryMode)
    ? "Send"
    : ["sent", "success"].includes(deliveryMode)
      ? "Sent"
      : deliveryMode === "error"
        ? "Retry"
        : deliveryMode === "not_configured"
          ? "Setup"
          : recipientEmail && hasResult
            ? "Ready"
            : recipientEmail
              ? "Set"
              : "Idle";

  setProgressRing(
    dashboardOverallProgressRing,
    overallValue,
    overallTone,
    overallTone === "warn",
    "User activity",
    overallRingText,
  );
  if (dashboardOverallProgressValue) {
    dashboardOverallProgressValue.textContent = overallRingText;
  }
  if (dashboardProgressTitle) {
    dashboardProgressTitle.textContent = overallTitle;
  }
  if (dashboardProgressMessage) {
    dashboardProgressMessage.textContent = overallMessage;
  }
  if (dashboardProgressSteps) {
    if (runMode === "running") {
      dashboardProgressSteps.textContent = "Analysis is currently running";
    } else if (hasResult && suspiciousMatches > 0) {
      dashboardProgressSteps.textContent = `${suspiciousMatches} finding${suspiciousMatches === 1 ? "" : "s"} flagged for review`;
    } else if (hasResult) {
      dashboardProgressSteps.textContent = "Latest run is ready for review";
    } else if (evidenceStep.complete) {
      dashboardProgressSteps.textContent = "Evidence is loaded and ready";
    } else {
      dashboardProgressSteps.textContent = "Waiting for activity";
    }
  }
  setProgressBadge(dashboardProgressStatus, overallStatusLabel, overallTone);

  setProgressRing(
    dashboardEvidenceRing,
    evidenceStep.value,
    evidenceStep.tone,
    evidenceStep.animate,
    "Evidence activity",
    evidenceRingText,
  );
  if (dashboardEvidenceValue) {
    dashboardEvidenceValue.textContent = evidenceRingText;
  }
  setProgressBadge(dashboardEvidenceStatus, evidenceStep.status, evidenceStep.tone);
  if (dashboardEvidenceNote) {
    dashboardEvidenceNote.textContent = evidenceStep.note;
  }

  setProgressRing(
    dashboardRunRing,
    runStep.value,
    runStep.tone,
    runStep.animate,
    "Analysis activity",
    runRingText,
  );
  if (dashboardRunValue) {
    dashboardRunValue.textContent = runRingText;
  }
  setProgressBadge(dashboardRunStatus, runStep.status, runStep.tone);
  if (dashboardRunNote) {
    dashboardRunNote.textContent = runStep.note;
  }

  setProgressRing(
    dashboardFindingsRing,
    findingsStep.value,
    findingsStep.tone,
    findingsStep.animate,
    "Findings activity",
    findingsRingText,
  );
  if (dashboardFindingsValue) {
    dashboardFindingsValue.textContent = findingsRingText;
  }
  setProgressBadge(dashboardFindingsStatus, findingsStep.status, findingsStep.tone);
  if (dashboardFindingsNote) {
    dashboardFindingsNote.textContent = findingsStep.note;
  }

  setProgressRing(
    dashboardDeliveryRing,
    deliveryStep.value,
    deliveryStep.tone,
    deliveryStep.animate,
    "Delivery activity",
    deliveryRingText,
  );
  if (dashboardDeliveryValue) {
    dashboardDeliveryValue.textContent = deliveryRingText;
  }
  setProgressBadge(dashboardDeliveryStatus, deliveryStep.status, deliveryStep.tone);
  if (dashboardDeliveryEmail) {
    const emailValue = dashboardDeliveryEmail.querySelector(".dashboard-activity-email-value");
    dashboardDeliveryEmail.hidden = !recipientEmail;
    dashboardDeliveryEmail.title = recipientEmail || "";
    if (emailValue) {
      emailValue.textContent = recipientEmail || "";
    } else {
      dashboardDeliveryEmail.textContent = recipientEmail || "";
    }
  }
  if (dashboardDeliveryNote) {
    dashboardDeliveryNote.textContent = deliveryStep.note;
  }

}

function updateDashboardRefreshTime(success = true) {
  if (!dashboardRefreshTime) {
    return;
  }

  const timestamp = new Date().toLocaleTimeString();
  dashboardRefreshTime.textContent = success
    ? `Tool health refreshed at ${timestamp}.`
    : `Tool refresh failed at ${timestamp}.`;
  setMessageState(dashboardRefreshTime, success ? "success" : "error");
}

function updateDashboardSnapshot() {
  const hasDashboardSnapshot =
    selectedFileLabel ||
    selectedFileMeta ||
    selectedProfileLabel ||
    selectedEmailLabel ||
    runReadinessLabel ||
    runReadinessHint;
  if (!hasDashboardSnapshot) {
    renderDashboardProgress(latestDashboardResult);
    return;
  }

  const selectedFile = dashboardFileInput?.files?.[0] || null;
  const profileDetails = getDashboardProfileDetails();
  const recipientEmail = outputEmail?.value?.trim() || currentAuthState.email || "";

  if (selectedFileLabel) {
    selectedFileLabel.textContent = selectedFile ? selectedFile.name : "No file selected";
  }

  if (selectedFileMeta) {
    selectedFileMeta.textContent = selectedFile
      ? `${formatBytes(selectedFile.size)} | ${selectedFile.type || "Unknown MIME"}`
      : "Choose a file to start a new case.";
  }

  if (selectedProfileLabel) {
    selectedProfileLabel.textContent = profileDetails.label;
  }

  if (selectedProfileHint) {
    selectedProfileHint.textContent = profileDetails.hint;
  }

  if (selectedEmailLabel) {
    selectedEmailLabel.textContent = recipientEmail || "Not set";
  }

  if (selectedEmailHint) {
    selectedEmailHint.textContent = recipientEmail
      ? outputEmail?.value?.trim()
        ? "Custom recipient queued for the next delivery."
        : "Using the signed-in email as the default recipient."
      : "Add an email address to enable output delivery.";
  }

  if (!runReadinessLabel || !runReadinessHint) {
    return;
  }

  if (dashboardRunState.mode === "running") {
    runReadinessLabel.textContent = "Running";
    runReadinessHint.textContent = dashboardRunState.message || "The latest dashboard action is in progress.";
    renderDashboardProgress(latestDashboardResult);
    return;
  }

  if (dashboardRunState.mode === "success") {
    runReadinessLabel.textContent = "Completed";
    runReadinessHint.textContent = dashboardRunState.message || "The latest dashboard action completed successfully.";
    renderDashboardProgress(latestDashboardResult);
    return;
  }

  if (dashboardRunState.mode === "error") {
    runReadinessLabel.textContent = "Needs Review";
    runReadinessHint.textContent = dashboardRunState.message || "The latest dashboard action needs attention.";
    renderDashboardProgress(latestDashboardResult);
    return;
  }

  runReadinessLabel.textContent = selectedFile ? "Ready" : "Waiting";
  runReadinessHint.textContent = selectedFile
    ? `Use ${profileDetails.label} to analyze ${selectedFile.name}.`
    : "Choose evidence and a profile to unlock the primary flow.";
  renderDashboardProgress(latestDashboardResult);
}

function bindDashboardInteractions() {
  analysisPresetButtons.forEach((button) => {
    button.addEventListener("click", () => {
      if (analysisTypeSelect) {
        analysisTypeSelect.value = button.dataset.analysisPreset || "general";
      }
      dashboardRunState = { mode: "idle", message: "", context: "analysis" };
      clearEmailDeliveryStatus();
      syncAnalysisPresetButtons();
      updateDashboardSnapshot();
    });
  });

  analysisTypeSelect?.addEventListener("change", () => {
    dashboardRunState = { mode: "idle", message: "", context: "analysis" };
    clearEmailDeliveryStatus();
    syncAnalysisPresetButtons();
    updateDashboardSnapshot();
  });

  dashboardFileInput?.addEventListener("change", () => {
    if (dashboardRunState.mode !== "running") {
      dashboardRunState = { mode: "idle", message: "", context: "analysis" };
    }
    clearEmailDeliveryStatus();
    updateDashboardSnapshot();
  });

  outputEmail?.addEventListener("input", () => {
    if (dashboardDeliveryState.status !== "running") {
      clearEmailDeliveryStatus();
    }
    updateDashboardSnapshot();
  });

  dashboardJumpButtons.forEach((button) => {
    button.addEventListener("click", () => {
      const targetId = button.dataset.dashboardJump;
      if (!targetId) {
        return;
      }

      document.getElementById(targetId)?.scrollIntoView({
        behavior: "smooth",
        block: "start",
      });
    });
  });

  resultViewTabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      setResultView(tab.dataset.resultView || "raw");
    });
  });

  syncAnalysisPresetButtons();
  updateDashboardSnapshot();
  setResultView("raw");
}

const readableLabels = {
  autopsy: "Autopsy",
  autopsy_scan: "Autopsy Triage",
  autopsy_workspace: "Autopsy Workspace",
  exiftool: "ExifTool",
  ftk_imager: "FTK Imager / Lite",
  ftk_imager_lite: "FTK Imager Lite",
  ftk_imager_scan: "FTK Imager / Lite Prep",
  hashdeep: "Hashdeep",
  native_workspace: "Native Workspace",
  osforensics: "OSForensics",
  osforensics_scan: "OSForensics Triage",
  osforensics_workspace: "OSForensics Workspace",
  tshark: "TShark",
  wireshark: "Wireshark",
  wireshark_workspace: "Wireshark Workspace",
};

function humanizeLabel(value, fallback = "Unknown") {
  const rawValue = String(value || "").trim();
  if (!rawValue) {
    return fallback;
  }

  const mappedLabel = readableLabels[rawValue.toLowerCase()];
  if (mappedLabel) {
    return mappedLabel;
  }

  return rawValue
    .replace(/[_-]+/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .replace(/\b\w/g, (char) => char.toUpperCase());
}

function normalizeWorkbenchToolName(toolName) {
  const normalized = String(toolName || "")
    .trim()
    .toLowerCase()
    .replace(/-/g, "_");

  if (normalized === "ftk_imager_lite") {
    return "ftk_imager";
  }

  return normalized;
}

function formatFileTypeLabel(fileType) {
  const rawValue = String(fileType || "").trim();
  if (!rawValue) {
    return "Not provided";
  }

  return /^[a-z0-9]+$/i.test(rawValue) && rawValue.length <= 8
    ? rawValue.toUpperCase()
    : rawValue;
}

function getStatusTone(status) {
  const normalizedStatus = String(status || "").trim().toLowerCase();
  if (["error", "failed"].includes(normalizedStatus)) {
    return "bad";
  }
  if (["warning", "warn", "partial", "unavailable"].includes(normalizedStatus)) {
    return "warn";
  }
  return "good";
}

function getWorkbenchToolLabel(result) {
  const toolKey = String(result.tool || "").trim().toLowerCase();
  const currentWorkbenchTool = getCurrentWorkbenchTool();

  if (toolKey === "native_workspace") {
    if (currentWorkbenchTool === "autopsy") {
      return "Autopsy Workspace";
    }
    if (currentWorkbenchTool === "wireshark") {
      return "Wireshark Workspace";
    }
  }

  if (toolKey) {
    return humanizeLabel(toolKey, "Workbench");
  }

  if (result.profile?.label) {
    return result.profile.label;
  }

  if (activeWorkbenchProfile?.label) {
    return activeWorkbenchProfile.label;
  }

  return "Workbench";
}

function getWorkbenchEvidenceLabel(result) {
  const evidenceId = result.evidence?.id ?? result.database?.evidence_file_id;
  return evidenceId === null || evidenceId === undefined ? "Not provided" : `DB ${evidenceId}`;
}

function getWorkbenchFileTypeLabel(result) {
  if (result.evidence?.file_type) {
    return formatFileTypeLabel(result.evidence.file_type);
  }

  if (result.evidence?.name) {
    return "Unknown";
  }

  return "Not provided";
}

const METADATA_PRIORITY_KEYS = [
  "FileName",
  "FileType",
  "MIMEType",
  "FileSize",
  "ImageSize",
  "ImageWidth",
  "ImageHeight",
  "CreateDate",
  "ModifyDate",
  "DateTimeOriginal",
  "Make",
  "Model",
  "LensModel",
  "Software",
  "GPSPosition",
  "GPSLatitude",
  "GPSLongitude",
  "Author",
  "Creator",
  "Title",
  "Description",
  "CompanyName",
  "ProductName",
];

const BASIC_METADATA_KEYS = new Set([
  "SourceFile",
  "ExifToolVersion",
  "FileName",
  "Directory",
  "FileSize",
  "FileModifyDate",
  "FileAccessDate",
  "FileCreateDate",
  "FilePermissions",
  "FileType",
  "FileTypeExtension",
  "MIMEType",
  "ImageWidth",
  "ImageHeight",
  "BitDepth",
  "ColorType",
  "Compression",
  "Filter",
  "Interlace",
  "ImageSize",
  "Megapixels",
  "scan_log",
]);

function isPlainObject(value) {
  return Boolean(value) && typeof value === "object" && !Array.isArray(value);
}

function looksLikeExtractedMetadata(value) {
  if (!isPlainObject(value)) {
    return false;
  }

  return [
    "ExifToolVersion",
    "SourceFile",
    "FileType",
    "MIMEType",
    "ImageSize",
    "FileName",
  ].some((key) => Object.prototype.hasOwnProperty.call(value, key));
}

function formatMetadataValue(value) {
  if (Array.isArray(value)) {
    return value.join(", ");
  }
  if (isPlainObject(value)) {
    return JSON.stringify(value);
  }
  return String(value ?? "");
}

function countRichMetadataFields(metadata) {
  if (!looksLikeExtractedMetadata(metadata)) {
    return 0;
  }

  return Object.keys(metadata).filter((key) => !BASIC_METADATA_KEYS.has(key)).length;
}

function formatExtractedMetadata(metadata) {
  if (!looksLikeExtractedMetadata(metadata)) {
    return JSON.stringify(metadata || {}, null, 2);
  }

  const preferredEntries = METADATA_PRIORITY_KEYS
    .filter((key) => Object.prototype.hasOwnProperty.call(metadata, key))
    .map((key) => `${key}: ${formatMetadataValue(metadata[key])}`);
  const scanLog = Array.isArray(metadata.scan_log) ? metadata.scan_log : [];
  const richFieldCount = countRichMetadataFields(metadata);
  const lines = [
    "Metadata Summary",
    "----------------",
  ];

  if (preferredEntries.length) {
    lines.push(...preferredEntries);
  } else {
    lines.push("No structured metadata fields were returned.");
  }

  lines.push("");
  if (richFieldCount > 0) {
    lines.push(`Rich metadata fields found: ${richFieldCount}`);
  } else {
    lines.push("Note: This file only exposes basic file/container metadata.");
    lines.push("Camera, GPS, author, or document-specific EXIF tags were not found.");
  }

  if (scanLog.length) {
    lines.push(`Extraction log entries: ${scanLog.length}`);
  }

  lines.push("");
  lines.push("Full Metadata JSON");
  lines.push("------------------");
  lines.push(JSON.stringify(metadata, null, 2));
  return lines.join("\n");
}

function formatToolExecutionOutput(toolExecution) {
  const payload = toolExecution || {};
  if (looksLikeExtractedMetadata(payload?.data)) {
    return formatExtractedMetadata(payload.data);
  }
  return JSON.stringify(payload, null, 2);
}

function formatWorkbenchPrimaryOutput(result) {
  const payload = result?.data || result;
  if (looksLikeExtractedMetadata(payload)) {
    return formatExtractedMetadata(payload);
  }
  return JSON.stringify(payload, null, 2);
}

function renderTools(tools) {
  const entries = Object.values(tools || {});
  const markup = entries
    .map((tool) => {
      const workbenchLink = tool.workbench_route
        ? `<a class="tool-link" href="${tool.workbench_route}">Open Lab</a>`
        : "";
      const summaryText = tool.available ? "Ready to use" : "Setup required";
      return `
        <article class="tool-card">
          <h3>${tool.name.toUpperCase()}</h3>
          <p>${summaryText}</p>
          <div class="tool-card-meta">
            ${workbenchLink}
          </div>
          <span class="tool-badge ${tool.status}">${humanizeLabel(tool.status, "Unknown")}</span>
        </article>
      `;
    })
    .join("");

  if (toolCards) {
    toolCards.innerHTML = markup;
  }

  if (dashboardToolList) {
    renderDashboardToolHealth(entries);
  }
}

function renderDashboardToolHealth(entries) {
  if (!dashboardToolList) {
    return;
  }

  if (!entries.length) {
    dashboardToolList.innerHTML = `
      <article class="dashboard-tool-health-empty">
        <strong>No tool data available</strong>
        <p>Refresh tool health to load the current analyzer snapshot.</p>
      </article>
    `;
    return;
  }

  const statusPriority = { error: 0, running: 1, ready: 2 };
  const sortedEntries = [...entries].sort((left, right) => {
    const leftPriority = statusPriority[left.status] ?? 3;
    const rightPriority = statusPriority[right.status] ?? 3;
    if (leftPriority !== rightPriority) {
      return leftPriority - rightPriority;
    }
    return String(left.name || "").localeCompare(String(right.name || ""));
  });

  const readyCount = sortedEntries.filter((tool) => tool.status === "ready").length;
  const runningCount = sortedEntries.filter((tool) => tool.status === "running").length;
  const errorCount = sortedEntries.filter((tool) => tool.status === "error").length;
  const workbenchCount = sortedEntries.filter((tool) => Boolean(tool.workbench_route)).length;

  const summaryMarkup = `
    <div class="dashboard-tool-health-summary">
      <article class="dashboard-tool-health-stat">
        <span>Total</span>
        <strong>${sortedEntries.length}</strong>
      </article>
      <article class="dashboard-tool-health-stat">
        <span>Ready</span>
        <strong>${readyCount}</strong>
      </article>
      <article class="dashboard-tool-health-stat">
        <span>Attention</span>
        <strong>${runningCount + errorCount}</strong>
      </article>
      <article class="dashboard-tool-health-stat">
        <span>Workbenches</span>
        <strong>${workbenchCount}</strong>
      </article>
    </div>
  `;

  const gridMarkup = sortedEntries
    .map((tool) => {
      const quickLink = tool.workbench_route
        ? `<a class="dashboard-tool-health-link" href="${tool.workbench_route}">Open workbench</a>`
        : `<span class="dashboard-tool-health-link muted">Built-in workflow</span>`;

      return `
        <article class="dashboard-tool-health-item status-${tool.status}">
          <div class="dashboard-tool-health-head">
            <strong>${tool.name}</strong>
            <span class="tool-badge ${tool.status}">${humanizeLabel(tool.status, "Unknown")}</span>
          </div>
          <p>${formatToolMeta(tool)}</p>
          ${quickLink}
        </article>
      `;
    })
    .join("");

  dashboardToolList.innerHTML = `
    ${summaryMarkup}
    <div class="dashboard-tool-health-grid">
      ${gridMarkup}
    </div>
  `;
}

function renderSummary(result) {
  latestDashboardResult = hasDashboardAnalysisResult(result) ? result : null;
  renderDashboardProgress(latestDashboardResult);
  setResultView("raw");
  renderToolOutput(result);
}

function renderToolOutput(result) {
  if (externalToolOutput) {
    externalToolOutput.textContent = formatToolExecutionOutput(result.tool_execution || {});
  }

  if (internalToolOutput) {
    internalToolOutput.textContent = JSON.stringify(result.internal_analysis || {}, null, 2);
  }
}

function renderDatabaseStatus(data) {
  const scopedData = data || {};
  if (dbStatusText) {
    dbStatusText.textContent = scopedData.status === "connected" ? "SQLite Connected" : "Unavailable";
  }
  if (dbStatusHint) {
    const scopeLabel = scopedData.account_email ? ` for ${scopedData.account_email}` : "";
    dbStatusHint.textContent = `${scopedData.analysis_runs ?? 0} analysis runs, ${scopedData.evidence_files ?? 0} evidence files, ${scopedData.tool_runs ?? 0} tool runs saved${scopeLabel}.`;
  }
  if (historyCount && typeof scopedData.analysis_runs === "number") {
    historyCount.textContent = String(scopedData.analysis_runs);
  }
  if (evidenceCount && typeof scopedData.evidence_files === "number") {
    evidenceCount.textContent = String(scopedData.evidence_files);
  }
  if (toolRunCount && typeof scopedData.tool_runs === "number") {
    toolRunCount.textContent = String(scopedData.tool_runs);
  }
}

function renderHistory(runs) {
  if (!historyList) {
    return;
  }

  const items = runs || [];
  if (!items.length) {
    historyList.innerHTML = `
      <article class="history-item">
        <strong>No analysis history yet</strong>
        <p>Run your first investigation to populate recent activity.</p>
      </article>
    `;
    if (latestMode) {
      latestMode.textContent = "No runs yet";
    }
    if (latestRunTime) {
      latestRunTime.textContent = "Run an analysis to populate history.";
    }
    return;
  }

  if (latestMode) {
    latestMode.textContent = `${items[0].analysis_type.toUpperCase()} | ${items[0].file_name}`;
  }
  if (latestRunTime) {
    latestRunTime.textContent = formatTimestamp(items[0].requested_at);
  }

  historyList.innerHTML = items
    .map(
      (run) => `
        <article class="history-item">
          <header>
            <div>
              <strong>${run.file_name}</strong>
              <span>${formatTimestamp(run.requested_at)}</span>
            </div>
            <span class="tool-badge ${run.external_status || "ready"}">${(run.analysis_type || "general").toUpperCase()}</span>
          </header>
          <p>${(run.summary || []).join(" | ") || "No summary available."}</p>
          <div class="history-meta">
            <span>Type: ${run.file_type}</span>
            <span>Size: ${run.file_size} bytes</span>
            <span>Internal: ${run.internal_status || "unknown"}</span>
            <span>External: ${run.external_status || "unknown"}</span>
            <span>Keyword hits: ${run.suspicious_match_count ?? 0}</span>
          </div>
        </article>
      `,
    )
    .join("");
}

function renderEvidence(files) {
  if (!evidenceList) {
    return;
  }

  const items = files || [];
  if (!items.length) {
    evidenceList.innerHTML = `
      <article class="history-item">
        <strong>No evidence stored yet</strong>
        <p>Upload evidence and it will be persisted to the database.</p>
      </article>
    `;
    return;
  }

  evidenceList.innerHTML = items
    .map(
      (file) => `
        <article class="history-item">
          <header>
            <div>
              <strong>${file.original_name}</strong>
              <span>${formatTimestamp(file.created_at)}</span>
            </div>
            <span class="tool-badge ready">DB ${file.id}</span>
          </header>
          <p>Source: ${file.source} | MIME: ${file.mime_type}</p>
          <div class="history-meta">
            <span>Type: ${file.file_type}</span>
            <span>Size: ${file.size} bytes</span>
            <span>MD5: ${(file.md5 || "n/a").slice(0, 12)}</span>
            <span>SHA256: ${(file.sha256 || "n/a").slice(0, 12)}</span>
          </div>
        </article>
      `,
    )
    .join("");
}

function getCurrentWorkbenchTool() {
  const path = window.location.pathname.split("/").filter(Boolean);
  if (path[0] === "workbench" && path[1]) {
    return normalizeWorkbenchToolName(path[1]);
  }
  return null;
}

function workbenchAllowsStoredEvidence() {
  return activeWorkbenchProfile?.show_stored_evidence !== false;
}

function getWorkbenchInputRequirementMessage() {
  return workbenchAllowsStoredEvidence()
    ? "Choose a file, source URL/path, or stored evidence record first."
    : "Choose a file or source URL/path first.";
}

function workbenchShowsSecondaryOutput() {
  return activeWorkbenchProfile?.show_secondary_output !== false;
}

function workbenchShowsLogSection() {
  return activeWorkbenchProfile?.show_log_section !== false;
}

function workbenchShowsHistorySection() {
  return activeWorkbenchProfile?.show_history_section !== false;
}

function syncWorkbenchLayout(profile) {
  const useInlineOutputActions = Boolean(profile?.inline_output_actions);
  const showStoredEvidence = profile?.show_stored_evidence !== false;
  const showSecondaryOutput = profile?.show_secondary_output !== false;
  const showLogSection = profile?.show_log_section !== false;
  const showHistorySection = profile?.show_history_section !== false;

  if (workbenchStoredEvidenceGroup) {
    workbenchStoredEvidenceGroup.hidden = !showStoredEvidence;
  }
  if (!showStoredEvidence && workbenchEvidenceSelect) {
    workbenchEvidenceSelect.value = "";
  }
  if (workbenchSummarySection) {
    workbenchSummarySection.hidden = Boolean(profile?.hide_summary_section);
  }
  if (workbenchInlineOutputActions) {
    workbenchInlineOutputActions.hidden = !useInlineOutputActions;
  }
  if (workbenchSecondaryOutputPanel) {
    workbenchSecondaryOutputPanel.hidden = !showSecondaryOutput;
  }
  if (workbenchLogSection) {
    workbenchLogSection.hidden = !showLogSection;
  }
  if (workbenchHistorySection) {
    workbenchHistorySection.hidden = !showHistorySection;
  }
  if (!workbenchOutputControls) {
    if (workbenchOutputActionsSection) {
      workbenchOutputActionsSection.hidden = useInlineOutputActions;
    }
    return;
  }

  if (useInlineOutputActions && workbenchInlineOutputActions) {
    workbenchInlineOutputActions.appendChild(workbenchOutputControls);
    if (workbenchOutputActionsSection) {
      workbenchOutputActionsSection.hidden = true;
    }
    return;
  }

  if (workbenchOutputActionsSection) {
    workbenchOutputActionsSection.hidden = false;
    workbenchOutputActionsSection.appendChild(workbenchOutputControls);
  }
}

function setWorkbenchStatus(message, isError = false) {
  const targets = [workbenchStatus, workbenchLaunchStatus].filter(Boolean);
  if (!targets.length) {
    return;
  }

  targets.forEach((element) => {
    element.textContent = message;
    setMessageState(element, isError ? "error" : "neutral");
  });
}

function setWorkbenchOutputActionStatus(message, tone = "neutral", hidden = false) {
  if (!workbenchOutputActionStatus) {
    return;
  }

  workbenchOutputActionStatus.textContent = message;
  setMessageState(workbenchOutputActionStatus, tone, hidden);
}

function setWorkbenchOutputVisibility(isVisible) {
  if (workbenchPrimaryOutputPanel) {
    workbenchPrimaryOutputPanel.hidden = !isVisible;
  }
  if (workbenchSecondaryOutputPanel) {
    workbenchSecondaryOutputPanel.hidden = !isVisible || !workbenchShowsSecondaryOutput();
  }
  workbenchOutputVisible = Boolean(isVisible);
}

function renderWorkbenchSummaryCards(cards = []) {
  if (!workbenchSummaryGrid) {
    return;
  }

  workbenchSummaryGrid.innerHTML = cards
    .map(
      (card) => `
        <article class="summary-card ${card.tone || "good"}">
          <span>${card.title}</span>
          <strong>${card.value}</strong>
        </article>
      `,
    )
    .join("");
}

function renderWorkbenchDefaultSummary() {
  const selectedEvidenceId = workbenchAllowsStoredEvidence() ? workbenchEvidenceSelect?.value : "";
  renderWorkbenchSummaryCards([
    { title: "Status", value: "Ready", tone: "good" },
    { title: "Tool", value: activeWorkbenchProfile?.label || "Workbench", tone: "good" },
    { title: "Evidence ID", value: selectedEvidenceId ? `DB ${selectedEvidenceId}` : "Not provided", tone: "good" },
    { title: "File Type", value: "Not provided", tone: "good" },
  ]);
}

function renderQueuedWorkbenchSummary(result) {
  renderWorkbenchSummaryCards([
    { title: "Status", value: "Prepared", tone: "good" },
    { title: "Tool", value: getWorkbenchToolLabel(result), tone: "good" },
    { title: "Evidence ID", value: getWorkbenchEvidenceLabel(result), tone: "good" },
    { title: "Output", value: "Hidden", tone: "good" },
  ]);
}

function updateWorkbenchOutputControls() {
  const hasResult = Boolean(activeWorkbenchResult);

  if (workbenchDisplayOutputButton) {
    workbenchDisplayOutputButton.disabled = !hasResult || workbenchOutputVisible;
  }
  if (workbenchSaveOutputButton) {
    workbenchSaveOutputButton.disabled = !hasResult;
  }
  if (workbenchRefreshOutputButton) {
    workbenchRefreshOutputButton.disabled = !hasResult;
  }
}

function syncWorkbenchLogFromResult(data) {
  const scanLog = data?.data?.scan_log || data?.scan_log || [];
  if (!scanLog.length) {
    return;
  }

  activeWorkbenchLog = scanLog;
  renderWorkbenchLogEntries(activeWorkbenchLog);
}

function resetWorkbenchOutputDisplay() {
  activeWorkbenchResult = null;
  setWorkbenchOutputVisibility(false);
  renderWorkbenchDefaultSummary();

  if (workbenchPrimaryOutput) {
    workbenchPrimaryOutput.textContent = activeWorkbenchProfile?.ready_message || "Run the selected tool to see actual output.";
  }
  if (workbenchSecondaryOutput && workbenchShowsSecondaryOutput()) {
    workbenchSecondaryOutput.textContent = "Workbench context and launch details will appear here.";
  }

  updateWorkbenchOutputControls();
}

function resetWorkbenchInputState() {
  if (toolFileInput) {
    toolFileInput.value = "";
  }
  if (workbenchSourceInput) {
    workbenchSourceInput.value = "";
  }
  if (workbenchAllowsStoredEvidence() && workbenchEvidenceSelect) {
    workbenchEvidenceSelect.value = "";
  }

  setWorkbenchFormatsExpanded(false);
  updateWorkbenchFilePickerState();
}

function resetWorkbenchToReadyState() {
  resetWorkbenchInputState();
  resetWorkbenchOutputDisplay();
  resetWorkbenchLog([
    {
      timestamp: new Date().toISOString(),
      step: activeWorkbenchProfile?.initial_log_step || "Workbench ready",
      status: "completed",
      detail: activeWorkbenchProfile?.engine,
    },
  ]);
}

function prepareWorkbenchOutput(data) {
  activeWorkbenchResult = data;
  setWorkbenchOutputVisibility(false);
  renderQueuedWorkbenchSummary(data);
  syncWorkbenchLogFromResult(data);
  setWorkbenchOutputActionStatus(
    "Output is ready. Choose Save Output, Refresh, or Display Output.",
    "success",
  );
  updateWorkbenchOutputControls();
}

function buildWorkbenchOutputFilename(result) {
  const toolLabel = String(result?.tool || getCurrentWorkbenchTool() || "workbench")
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
  const timestamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\..+$/, "");
  return `${toolLabel || "workbench"}-output-${timestamp}.json`;
}

function displayWorkbenchOutput() {
  if (!activeWorkbenchResult) {
    setWorkbenchOutputActionStatus("No temporary output is ready yet.", "error");
    return;
  }

  setWorkbenchOutputVisibility(true);
  renderWorkbenchResult(activeWorkbenchResult);
  setWorkbenchOutputActionStatus("Output is now displayed on screen.", "success");
  updateWorkbenchOutputControls();
}

function saveWorkbenchOutput() {
  if (!activeWorkbenchResult) {
    setWorkbenchOutputActionStatus("No temporary output is ready to save.", "error");
    return;
  }

  const filename = buildWorkbenchOutputFilename(activeWorkbenchResult);
  const blob = new Blob([JSON.stringify(activeWorkbenchResult, null, 2)], { type: "application/json" });
  const downloadUrl = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = downloadUrl;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(downloadUrl);

  setWorkbenchOutputActionStatus(`Output saved as ${filename}.`, "success");
}

function refreshWorkbenchOutput() {
  if (!activeWorkbenchResult) {
    setWorkbenchOutputActionStatus("No temporary output is available to refresh.", "error");
    return;
  }

  resetWorkbenchToReadyState();
  setWorkbenchOutputActionStatus("Page refreshed. Previous file and result have been cleared.", "success");
  setWorkbenchStatus(activeWorkbenchProfile?.ready_message || "Choose evidence to start.");
}

function setWorkbenchFormatsExpanded(expanded = false) {
  if (!workbenchFormatToggle || !workbenchFormatsPanel) {
    return;
  }

  workbenchFormatToggle.setAttribute("aria-expanded", expanded ? "true" : "false");
  workbenchFormatsPanel.hidden = !expanded;
}

function updateWorkbenchFilePickerState() {
  const selectedFile = toolFileInput?.files?.[0] || null;
  const formatCount = activeWorkbenchProfile?.accepted_formats?.length || 0;

  if (workbenchFileName) {
    workbenchFileName.textContent = selectedFile ? selectedFile.name : "Choose file";
  }

  if (workbenchFileHint) {
    workbenchFileHint.textContent = selectedFile
      ? `${formatBytes(selectedFile.size)} | ${selectedFile.type || "Selected evidence file"}`
      : `${formatCount} supported format${formatCount === 1 ? "" : "s"} available`;
  }

  if (workbenchFileTrigger) {
    workbenchFileTrigger.classList.toggle("has-file", Boolean(selectedFile));
    workbenchFileTrigger.title = selectedFile ? selectedFile.name : "Choose a local evidence file";
  }

  if (workbenchFormatToggleCount) {
    workbenchFormatToggleCount.textContent = `${formatCount} format${formatCount === 1 ? "" : "s"}`;
  }
}

function setWorkbenchLaunchMode(profile) {
  const isLaunchOnly = Boolean(profile?.launch_only);
  document.body.classList.toggle("workbench-launch-only", isLaunchOnly);
  workbenchRoot?.classList.toggle("is-launch-only", isLaunchOnly);

  if (workbenchLaunchPanel) {
    workbenchLaunchPanel.hidden = !isLaunchOnly;
  }
  if (!isLaunchOnly) {
    return;
  }

  if (workbenchLaunchTitle) {
    workbenchLaunchTitle.textContent = profile?.launch_panel_title || profile?.secondary_action || "Launch Tool";
  }
  if (workbenchLaunchCopy) {
    workbenchLaunchCopy.textContent =
      profile?.launch_panel_copy || "Opening the installed Windows tool from this workbench.";
  }
  if (workbenchLaunchButton) {
    workbenchLaunchButton.textContent = profile?.secondary_action || "Launch Tool";
  }
}

function renderWorkbenchLogEntries(entries) {
  if (!workbenchLogOutput) {
    return;
  }

  const items = entries || [];
  if (!items.length) {
    workbenchLogOutput.textContent = activeWorkbenchProfile?.empty_log_text || "Tool activity will appear here.";
    return;
  }

  workbenchLogOutput.textContent = items
    .map((entry) => {
      const time = entry.timestamp ? formatTimestamp(entry.timestamp) : "Now";
      const detail = entry.detail ? ` | ${entry.detail}` : "";
      return `[${time}] ${String(entry.status || "info").toUpperCase()} | ${entry.step}${detail}`;
    })
    .join("\n");
}

function resetWorkbenchLog(initialEntries = []) {
  activeWorkbenchLog = [...initialEntries];
  renderWorkbenchLogEntries(activeWorkbenchLog);
}

function appendWorkbenchLog(step, status = "info", detail = "") {
  activeWorkbenchLog.push({
    timestamp: new Date().toISOString(),
    step,
    status,
    detail,
  });
  renderWorkbenchLogEntries(activeWorkbenchLog);
}

function getWorkbenchRelevantToolNames(tool) {
  if (tool === "wireshark") {
    return ["wireshark", "tshark", "wireshark_workspace"];
  }
  if (tool === "osforensics") {
    return ["osforensics", "osforensics_scan", "osforensics_workspace"];
  }
  if (tool === "ftk_imager") {
    return ["ftk_imager", "ftk_imager_scan"];
  }
  if (tool === "autopsy") {
    return ["autopsy", "autopsy_scan", "autopsy_workspace"];
  }
  return [tool];
}

function renderWorkbenchProfile(profile) {
  activeWorkbenchProfile = profile;

  if (workbenchEyebrow) {
    workbenchEyebrow.textContent = profile.label;
  }
  if (workbenchTitle) {
    workbenchTitle.textContent = profile.label;
  }
  if (workbenchHeadline) {
    workbenchHeadline.textContent = profile.label;
  }
  if (workbenchDescription) {
    workbenchDescription.textContent = profile.description;
  }
  if (workbenchEngine) {
    workbenchEngine.textContent = profile.engine;
  }
  if (workbenchToolStatus) {
    workbenchToolStatus.textContent = humanizeLabel(profile.status?.status, "Unknown");
  }
  if (workbenchToolHint) {
    workbenchToolHint.textContent = profile.status?.hint || profile.status?.path || "Tool status unavailable.";
  }
  if (workbenchFormatCount) {
    workbenchFormatCount.textContent = String(profile.accepted_formats?.length || 0);
  }
  if (workbenchActionTitle) {
    workbenchActionTitle.textContent = profile.primary_action;
  }
  if (toolFileInput) {
    toolFileInput.setAttribute("accept", profile.accept_attribute || "");
  }
  if (workbenchSourceInput) {
    workbenchSourceInput.placeholder = profile.source_placeholder || "Paste a remote URL or a project path";
  }
  if (workbenchPrimaryButton) {
    workbenchPrimaryButton.textContent = profile.primary_action || "Run Tool";
  }
  if (workbenchSecondaryButton) {
    if (profile.secondary_route && profile.secondary_action) {
      workbenchSecondaryButton.textContent = profile.secondary_action;
      setElementVisibility(workbenchSecondaryButton, true);
    } else {
      setElementVisibility(workbenchSecondaryButton, false);
    }
  }
  if (workbenchWorkspaceButton) {
    if (profile.workspace_route && profile.workspace_action) {
      workbenchWorkspaceButton.textContent = profile.workspace_action;
      setElementVisibility(workbenchWorkspaceButton, true);
    } else {
      setElementVisibility(workbenchWorkspaceButton, false);
    }
  }
  if (workbenchFormats) {
    workbenchFormats.innerHTML = (profile.accepted_formats || [])
      .map((format) => `<span class="format-chip">${format}</span>`)
      .join("");
  }
  setWorkbenchLaunchMode(profile);
  syncWorkbenchLayout(profile);
  setWorkbenchFormatsExpanded(false);
  updateWorkbenchFilePickerState();
  resetWorkbenchOutputDisplay();
  setWorkbenchOutputActionStatus("Run the selected tool to prepare temporary output.");
  if (workbenchLogTag) {
    workbenchLogTag.textContent = profile.log_section_tag || "Live Activity";
  }
  if (workbenchLogTitle) {
    workbenchLogTitle.textContent = profile.log_section_title || "Tool activity and related backend events";
  }
  if (workbenchHistoryTag) {
    workbenchHistoryTag.textContent = profile.history_section_tag || "Recent Activity";
  }
  if (workbenchHistoryTitle) {
    workbenchHistoryTitle.textContent = profile.history_section_title || "Latest backend activity for this lab";
  }

  resetWorkbenchLog([
    {
      timestamp: new Date().toISOString(),
      step: profile.initial_log_step || "Workbench ready",
      status: "completed",
      detail: profile.engine,
    },
  ]);
  setWorkbenchStatus(profile.ready_message || "Choose evidence to start.");
}

function renderToolLabs(profiles) {
  if (!labsGrid) {
    return;
  }

  const items = Object.values(profiles || {});
  labsGrid.innerHTML = items
    .map((profile) => {
      const hasDirectLaunch = Boolean(profile.secondary_route);
      const cardAttributes = [
        `tabindex="0"`,
        `role="button"`,
        `data-lab-route="${profile.page_route}"`,
        `data-lab-name="${profile.label}"`,
      ];
      if (hasDirectLaunch) {
        cardAttributes.push(`data-lab-launch-route="${profile.secondary_route}"`);
        cardAttributes.push(`data-lab-launch-label="${profile.secondary_action || "Open Tool"}"`);
      }

      const primaryAction = `<a class="button primary" href="${profile.page_route}" data-lab-open="true">Open Lab</a>`;
      const launchAction = hasDirectLaunch
        ? `<button class="button secondary" type="button" data-lab-launch="true">${profile.secondary_action || "Launch Tool"}</button>`
        : "";

      return `
        <article class="lab-card lab-card-interactive" ${cardAttributes.join(" ")}>
          <p class="section-tag">${profile.engine}</p>
          <h3>${profile.label}</h3>
          <p>${profile.description}</p>
          <p>${profile.status?.hint || "Tool status unavailable."}</p>
          <div class="lab-card-extra" hidden>
            <p><strong>Status:</strong> ${humanizeLabel(profile.status?.status || "unknown", "Unknown")}</p>
            <p><strong>Primary action:</strong> ${profile.primary_action || "Open workspace"}</p>
          </div>
          <div class="action-row">
            ${primaryAction}
            ${launchAction}
            <button class="button ghost" type="button" data-lab-toggle="true">Quick View</button>
          </div>
          <p class="status-line" data-lab-status hidden></p>
        </article>
      `;
    })
    .join("");
}

function openLabCard(card) {
  if (!card) {
    return;
  }

  const route = card.dataset.labRoute;
  if (route) {
    window.location.href = route;
  }
}

async function launchLabCard(card, triggerButton = null) {
  if (!card) {
    return;
  }

  const launchRoute = card.dataset.labLaunchRoute;
  if (!launchRoute) {
    openLabCard(card);
    return;
  }

  const actionButton =
    triggerButton || card.querySelector("[data-lab-launch]") || card.querySelector("[data-lab-open]");
  const statusLine = card.querySelector("[data-lab-status]");
  const launchLabel = card.dataset.labLaunchLabel || "Open Tool";
  const toolName = card.dataset.labName || "tool";

  setDashboardActionBusy(actionButton, true);
  if (statusLine) {
    statusLine.textContent = `${launchLabel} in progress...`;
    setMessageState(statusLine, "neutral");
  }

  try {
    const response = await fetch(launchRoute, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({}),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || data.message || `Could not launch ${toolName}`);
    }

    if (statusLine) {
      statusLine.textContent = data.message || `${toolName} launched successfully.`;
      setMessageState(statusLine, "success");
    }
  } catch (error) {
    if (statusLine) {
      statusLine.textContent = error.message;
      setMessageState(statusLine, "error");
    }
  } finally {
    setDashboardActionBusy(actionButton, false);
  }
}

function bindLabInteractions() {
  if (!labsGrid || labsGrid.dataset.interactiveBound === "true") {
    return;
  }

  labsGrid.dataset.interactiveBound = "true";

  labsGrid.addEventListener("click", (event) => {
    const toggleButton = event.target.closest("[data-lab-toggle]");
    const launchButton = event.target.closest("[data-lab-launch]");
    const openButton = event.target.closest("[data-lab-open]");
    const card = event.target.closest(".lab-card-interactive");

    if (toggleButton && card) {
      event.preventDefault();
      event.stopPropagation();
      const extra = card.querySelector(".lab-card-extra");
      const expanded = card.classList.toggle("is-expanded");
      if (extra) {
        extra.hidden = !expanded;
      }
      toggleButton.textContent = expanded ? "Hide Details" : "Quick View";
      return;
    }

    if (launchButton && card) {
      event.preventDefault();
      event.stopPropagation();
      void launchLabCard(card, launchButton);
      return;
    }

    if (openButton && card) {
      return;
    }

    if (!card) {
      return;
    }

    openLabCard(card);
  });

  labsGrid.addEventListener("keydown", (event) => {
    const card = event.target.closest(".lab-card-interactive");
    if (!card || event.target.closest("[data-lab-open], [data-lab-launch], [data-lab-toggle]")) {
      return;
    }

    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      void openLabCard(card);
    }
  });
}

function renderWorkbenchEvidenceOptions(files) {
  if (!workbenchEvidenceSelect) {
    return;
  }

  const items = files || [];
  const selectedEvidenceId = workbenchAllowsStoredEvidence() ? workbenchEvidenceSelect.value : "";
  activeWorkbenchEvidenceRecords = items;
  if (workbenchEvidenceCount) {
    workbenchEvidenceCount.textContent = String(items.length);
  }

  const options = [
    '<option value="">Select stored evidence</option>',
    ...items.map(
      (file) => `<option value="${file.id}">DB ${file.id} | ${file.original_name} | ${file.file_type} | ${file.size} bytes</option>`,
    ),
  ];
  workbenchEvidenceSelect.innerHTML = options.join("");
  if (selectedEvidenceId && items.some((file) => String(file.id) === selectedEvidenceId)) {
    workbenchEvidenceSelect.value = selectedEvidenceId;
  } else {
    workbenchEvidenceSelect.value = "";
  }
}

function getWorkbenchEvidenceRecordById(evidenceId) {
  const numericEvidenceId = Number(evidenceId);
  if (!numericEvidenceId) {
    return null;
  }

  return activeWorkbenchEvidenceRecords.find((file) => Number(file.id) === numericEvidenceId) || null;
}

function buildWorkbenchResultFromSavedRun(run) {
  const rawOutput = run.raw_output || {};
  const evidenceRecord = getWorkbenchEvidenceRecordById(run.evidence_file_id);

  return {
    ...rawOutput,
    status: rawOutput.status || run.status || "success",
    tool: rawOutput.tool || run.tool_name || activeWorkbenchProfile?.tool,
    evidence: evidenceRecord
      ? {
          id: evidenceRecord.id,
          name: evidenceRecord.original_name,
          file_type: evidenceRecord.file_type,
          mime_type: evidenceRecord.mime_type,
          size: evidenceRecord.size,
          md5: evidenceRecord.md5,
          sha256: evidenceRecord.sha256,
        }
      : (run.evidence_file_id
          ? {
              id: run.evidence_file_id,
            }
          : null),
    profile: activeWorkbenchProfile,
    database: rawOutput.database || (run.evidence_file_id ? { evidence_file_id: run.evidence_file_id } : null),
    executed_at: run.executed_at,
  };
}

function hydrateWorkbenchFromLatestRun(runs, tool) {
  const relevantTools = getWorkbenchRelevantToolNames(tool);
  const items = (runs || []).filter((run) => relevantTools.includes(String(run.tool_name || "").toLowerCase()));
  if (!items.length) {
    return;
  }

  const preferredRun = items.find((run) => String(run.execution_mode || "").toLowerCase() === "workbench") || items[0];
  if (preferredRun.evidence_file_id && workbenchEvidenceSelect && workbenchAllowsStoredEvidence()) {
    workbenchEvidenceSelect.value = String(preferredRun.evidence_file_id);
  }

  renderWorkbenchResult(buildWorkbenchResultFromSavedRun(preferredRun));
  setWorkbenchStatus(
    preferredRun.evidence_file_id
      ? `Showing latest saved result from DB ${preferredRun.evidence_file_id}.`
      : "Showing the latest saved workbench result.",
  );
}

function renderWorkbenchResult(data) {
  const metadataCount = countRichMetadataFields(data?.data);
  renderWorkbenchSummaryCards([
    { title: "Status", value: humanizeLabel(data.status, "Unknown"), tone: getStatusTone(data.status) },
    { title: "Tool", value: getWorkbenchToolLabel(data), tone: "good" },
    { title: "Evidence ID", value: getWorkbenchEvidenceLabel(data), tone: "good" },
    metadataCount > 0
      ? { title: "Metadata Fields", value: String(metadataCount), tone: "good" }
      : { title: "File Type", value: getWorkbenchFileTypeLabel(data), tone: "good" },
  ]);

  if (workbenchPrimaryOutput) {
    workbenchPrimaryOutput.textContent = formatWorkbenchPrimaryOutput(data);
  }
  if (workbenchSecondaryOutput && workbenchShowsSecondaryOutput()) {
    workbenchSecondaryOutput.textContent = JSON.stringify(
      {
        tool: getWorkbenchToolLabel(data),
        status: humanizeLabel(data.status, "Unknown"),
        evidence: data.evidence || null,
        profile: data.profile || activeWorkbenchProfile,
        database: data.database || null,
      },
      null,
      2,
    );
  }

  syncWorkbenchLogFromResult(data);
}

function renderWorkbenchRecentLogs(runs, tool) {
  if (!workbenchRecentLogs || !workbenchShowsHistorySection()) {
    return;
  }

  const relevantTools = getWorkbenchRelevantToolNames(tool);
  const items = (runs || []).filter((run) => relevantTools.includes(String(run.tool_name || "").toLowerCase()));
  if (!items.length) {
    workbenchRecentLogs.innerHTML = `
      <article class="history-item">
        <strong>No recent activity yet</strong>
        <p>${activeWorkbenchProfile?.empty_history_text || "Run this lab once and recent backend activity will appear here."}</p>
      </article>
    `;
    return;
  }

  workbenchRecentLogs.innerHTML = items
    .map((run) => {
      const rawOutput = run.raw_output || {};
      const logLines = rawOutput.data?.scan_log || rawOutput.scan_log || [];
      const preview = logLines.length
        ? logLines
            .slice(0, 4)
            .map((entry) => `${entry.status || "info"}: ${entry.step}`)
            .join(" | ")
        : (run.summary || "No scan log summary.");
      return `
        <article class="history-item">
          <header>
            <div>
              <strong>${humanizeLabel(run.tool_name, "Tool Run")}</strong>
              <span>${formatTimestamp(run.executed_at)}</span>
            </div>
            <span class="tool-badge ${run.status || "ready"}">${(run.execution_mode || "workbench").toUpperCase()}</span>
          </header>
          <p>${preview}</p>
          <pre class="mini-console">${JSON.stringify(logLines.length ? logLines : rawOutput, null, 2).slice(0, 600)}</pre>
        </article>
      `;
    })
    .join("");
}

async function loadWorkbenchRecentLogs(options = {}) {
  const tool = getCurrentWorkbenchTool();
  const shouldRenderHistory = Boolean(workbenchRecentLogs && workbenchShowsHistorySection());
  if (!tool || (!shouldRenderHistory && !options.hydrateLatestResult)) {
    return;
  }

  try {
    const response = await fetch("/api/tool-runs?limit=20");
    if (!response.ok) {
      throw new Error("Could not load tool log history");
    }
    const data = await response.json();
    if (shouldRenderHistory) {
      renderWorkbenchRecentLogs(data.runs || [], tool);
    }
    if (options.hydrateLatestResult) {
      hydrateWorkbenchFromLatestRun(data.runs || [], tool);
    }
  } catch (error) {
    if (shouldRenderHistory) {
      workbenchRecentLogs.innerHTML = `
        <article class="history-item">
          <strong>Tool logs unavailable</strong>
          <p>${error.message}</p>
        </article>
      `;
    }
  }
}

async function loadToolLabs() {
  if (!labsGrid) {
    return;
  }

  try {
    const response = await fetch("/api/tool-profiles");
    if (!response.ok) {
      throw new Error("Could not load tool workbenches");
    }

    const data = await response.json();
    renderToolLabs(data.profiles || {});
    bindLabInteractions();
  } catch (error) {
    labsGrid.innerHTML = `
      <article class="feature-card">
        <h3>Tools unavailable</h3>
        <p>${error.message}</p>
      </article>
    `;
  }
}

async function loadWorkbenchEvidence() {
  if (!workbenchRoot) {
    return;
  }

  try {
    const response = await fetch("/api/evidence?limit=20");
    if (!response.ok) {
      throw new Error("Could not load stored evidence");
    }
    const data = await response.json();
    renderWorkbenchEvidenceOptions(data.files || []);
  } catch (error) {
    if (workbenchAllowsStoredEvidence()) {
      setWorkbenchStatus(error.message, true);
    }
  }
}

async function loadWorkbench() {
  const tool = getCurrentWorkbenchTool();
  if (!workbenchRoot || !tool) {
    return;
  }

  try {
    const response = await fetch(`/api/tool-profiles/${tool}`);
    if (!response.ok) {
      throw new Error("Workbench profile could not be loaded");
    }

    const profile = await response.json();
    renderWorkbenchProfile(profile);
    if (profile.launch_only) {
      setWorkbenchStatus(profile.ready_message || "Opening the installed Windows tool.");
      if (profile.auto_launch) {
        await launchWorkbenchDirect(true);
      }
      return;
    }
    await loadWorkbenchEvidence();
    await loadWorkbenchRecentLogs();
  } catch (error) {
    setWorkbenchStatus(error.message, true);
    setWorkbenchOutputActionStatus(error.message, "error");
    setWorkbenchOutputVisibility(true);
    if (workbenchPrimaryOutput) {
      workbenchPrimaryOutput.textContent = `Error: ${error.message}`;
    }
  }
}

async function launchWorkbenchDirect(isAutomatic = false) {
  if (!activeWorkbenchProfile?.secondary_route) {
    return;
  }

  const launchLabel = activeWorkbenchProfile.secondary_action || "Launch Tool";
  setDashboardActionBusy(workbenchLaunchButton, true);
  setWorkbenchStatus(
    isAutomatic
      ? `${launchLabel} starting automatically...`
      : `${launchLabel} in progress...`,
  );

  try {
    const response = await fetch(activeWorkbenchProfile.secondary_route, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({}),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || data.message || `Could not launch ${activeWorkbenchProfile.label}`);
    }

    const launchMessage = data.message || `${launchLabel} launched successfully.`;
    setWorkbenchStatus(launchMessage);
    if (workbenchLaunchCopy) {
      workbenchLaunchCopy.textContent = launchMessage;
    }
  } catch (error) {
    setWorkbenchStatus(error.message, true);
    if (workbenchLaunchCopy) {
      workbenchLaunchCopy.textContent = error.message;
    }
  } finally {
    setDashboardActionBusy(workbenchLaunchButton, false);
  }
}

async function resolveWorkbenchEvidenceId(tool) {
  if (toolFileInput?.files?.length) {
    const file = toolFileInput.files[0];
    const formData = new FormData();
    formData.append("file", file);
    formData.append("source", `workbench_import:${tool}`);
    appendWorkbenchLog("Uploading selected evidence into the database");

    const response = await fetch("/api/evidence/import", {
      method: "POST",
      body: formData,
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Could not store workbench evidence");
    }
    await loadWorkbenchEvidence();
    return data.evidence?.id;
  }

  const sourceValue = workbenchSourceInput?.value?.trim();
  if (sourceValue) {
    const formData = new FormData();
    formData.append("file_path", sourceValue);
    formData.append("source", `workbench_import:${tool}:source`);
    appendWorkbenchLog("Importing evidence from URL or path", "info", sourceValue);

    const response = await fetch("/api/evidence/import", {
      method: "POST",
      body: formData,
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Could not import evidence from the source bar");
    }
    await loadWorkbenchEvidence();
    return data.evidence?.id;
  }

  const selectedEvidenceId = workbenchAllowsStoredEvidence() ? workbenchEvidenceSelect?.value : "";
  if (selectedEvidenceId) {
    appendWorkbenchLog("Using stored evidence record", "completed", `DB ${selectedEvidenceId}`);
    return Number(selectedEvidenceId);
  }

  throw new Error(getWorkbenchInputRequirementMessage());
}

async function runWorkbenchPrimary() {
  const tool = getCurrentWorkbenchTool();
  if (!tool || !activeWorkbenchProfile) {
    return;
  }

  const formData = new FormData();
  if (toolFileInput?.files?.length) {
    formData.append("file", toolFileInput.files[0]);
    resetWorkbenchLog();
    appendWorkbenchLog("Workbench request created");
    appendWorkbenchLog("Using uploaded file", "completed", toolFileInput.files[0].name);
  } else if (workbenchSourceInput?.value?.trim()) {
    const sourceValue = workbenchSourceInput.value.trim();
    formData.append("file_path", sourceValue);
    resetWorkbenchLog();
    appendWorkbenchLog("Workbench request created");
    appendWorkbenchLog("Using URL or path source", "completed", sourceValue);
  } else if (workbenchAllowsStoredEvidence() && workbenchEvidenceSelect?.value) {
    formData.append("evidence_file_id", workbenchEvidenceSelect.value);
    resetWorkbenchLog();
    appendWorkbenchLog("Workbench request created");
    appendWorkbenchLog("Using stored database evidence", "completed", `DB ${workbenchEvidenceSelect.value}`);
  } else {
    setWorkbenchStatus(getWorkbenchInputRequirementMessage(), true);
    return;
  }

  resetWorkbenchOutputDisplay();
  setWorkbenchOutputActionStatus("Generating new temporary output...", "warn");
  setWorkbenchStatus(`${activeWorkbenchProfile.primary_action} in progress...`);
  appendWorkbenchLog(`Submitting ${activeWorkbenchProfile.activity_label || "tool"} request`);

  try {
    const response = await fetch(activeWorkbenchProfile.primary_route, {
      method: "POST",
      body: formData,
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || data.message || "Workbench execution failed");
    }

    appendWorkbenchLog(`${activeWorkbenchProfile.primary_action} response received`, "completed");
    prepareWorkbenchOutput(data);
    if (data.database) {
      renderDatabaseStatus(data.database);
    }
    await loadWorkbenchEvidence();
    await loadWorkbenchRecentLogs();
    setWorkbenchStatus(`${activeWorkbenchProfile.primary_action} completed. Output is ready to save, refresh, or display.`);
  } catch (error) {
    appendWorkbenchLog(`${activeWorkbenchProfile.primary_action} failed`, "error", error.message);
    setWorkbenchStatus(error.message, true);
    setWorkbenchOutputActionStatus(error.message, "error");
    setWorkbenchOutputVisibility(true);
    updateWorkbenchOutputControls();
    if (workbenchPrimaryOutput) {
      workbenchPrimaryOutput.textContent = `Error: ${error.message}`;
    }
  }
}

async function runWorkbenchSecondary() {
  const tool = getCurrentWorkbenchTool();
  if (!tool || !activeWorkbenchProfile?.secondary_route) {
    return;
  }

  try {
    resetWorkbenchLog();
    appendWorkbenchLog("Preparing GUI tool launch");
    resetWorkbenchOutputDisplay();
    setWorkbenchOutputActionStatus("Preparing temporary output for the selected tool...", "warn");
    const evidenceId = await resolveWorkbenchEvidenceId(tool);
    setWorkbenchStatus(`${activeWorkbenchProfile.secondary_action} in progress...`);
    appendWorkbenchLog("Sending GUI launch request", "info", `DB ${evidenceId}`);

    const response = await fetch(activeWorkbenchProfile.secondary_route, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        evidence_file_id: evidenceId,
        analysis_type: tool === "wireshark" ? "network" : "general",
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || data.message || "Could not open tool");
    }

    appendWorkbenchLog("GUI tool launch acknowledged by backend", "completed");
    prepareWorkbenchOutput(data);
    await loadWorkbenchEvidence();
    await loadWorkbenchRecentLogs();
    setWorkbenchStatus(`${activeWorkbenchProfile.secondary_action} completed. Output is ready to save, refresh, or display.`);
  } catch (error) {
    appendWorkbenchLog("GUI launch failed", "error", error.message);
    setWorkbenchStatus(error.message, true);
    setWorkbenchOutputActionStatus(error.message, "error");
    setWorkbenchOutputVisibility(true);
    updateWorkbenchOutputControls();
    if (workbenchSecondaryOutput && workbenchShowsSecondaryOutput()) {
      workbenchSecondaryOutput.textContent = `Error: ${error.message}`;
    } else if (workbenchPrimaryOutput) {
      workbenchPrimaryOutput.textContent = `Error: ${error.message}`;
    }
  }
}

async function runWorkbenchWorkspace() {
  const tool = getCurrentWorkbenchTool();
  if (!tool || !activeWorkbenchProfile?.workspace_route) {
    return;
  }

  try {
    resetWorkbenchLog();
    appendWorkbenchLog(`Preparing ${activeWorkbenchProfile.workspace_action || "native workspace"} launch`);
    resetWorkbenchOutputDisplay();
    setWorkbenchOutputActionStatus("Preparing temporary workspace output...", "warn");

    let evidenceId = null;
    if (toolFileInput?.files?.length || workbenchSourceInput?.value?.trim() || (workbenchAllowsStoredEvidence() && workbenchEvidenceSelect?.value)) {
      evidenceId = await resolveWorkbenchEvidenceId(tool);
    }

    setWorkbenchStatus(`${activeWorkbenchProfile.workspace_action} in progress...`);
    appendWorkbenchLog(`Sending ${activeWorkbenchProfile.workspace_action || "native workspace"} request`);

    const response = await fetch(activeWorkbenchProfile.workspace_route, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        evidence_file_id: evidenceId,
        workspace_path: window.location.pathname,
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || data.message || "Could not launch the native workspace");
    }

    appendWorkbenchLog(`${activeWorkbenchProfile.workspace_action || "Native workspace"} acknowledged`, "completed");
    prepareWorkbenchOutput(data);
    await loadWorkbenchEvidence();
    await loadWorkbenchRecentLogs();
    setWorkbenchStatus(`${activeWorkbenchProfile.workspace_action} completed. Output is ready to save, refresh, or display.`);
  } catch (error) {
    appendWorkbenchLog(`${activeWorkbenchProfile.workspace_action || "Native workspace"} failed`, "error", error.message);
    setWorkbenchStatus(error.message, true);
    setWorkbenchOutputActionStatus(error.message, "error");
    setWorkbenchOutputVisibility(true);
    updateWorkbenchOutputControls();
    if (workbenchSecondaryOutput && workbenchShowsSecondaryOutput()) {
      workbenchSecondaryOutput.textContent = `Error: ${error.message}`;
    } else if (workbenchPrimaryOutput) {
      workbenchPrimaryOutput.textContent = `Error: ${error.message}`;
    }
  }
}

async function fetchTools() {
  setDashboardActionBusy(refreshToolsButton, true);
  if (dashboardRefreshTime) {
    dashboardRefreshTime.textContent = "Refreshing tool health...";
    setMessageState(dashboardRefreshTime, "neutral");
  }

  try {
    const response = await fetch("/api/tools");
    if (!response.ok) {
      throw new Error("Tool status request failed");
    }

    const data = await response.json();
    renderTools(data.tools);
    updateDashboardRefreshTime(true);
  } catch (error) {
    const offlineCard =
      "<article class='tool-card'><h3>API Offline</h3><p>Start the backend server with python backend/main.py --serve</p></article>";
    const dashboardOfflineCard = `
      <article class="dashboard-tool-health-empty">
        <strong>Tool health unavailable</strong>
        <p>Start the backend server and refresh to load the current analyzer snapshot.</p>
      </article>
    `;
    if (toolCards) {
      toolCards.innerHTML = offlineCard;
    }
    if (dashboardToolList) {
      dashboardToolList.innerHTML = dashboardOfflineCard;
    }
    setStatus("Backend server is offline.", true);
    updateDashboardRefreshTime(false);
  } finally {
    setDashboardActionBusy(refreshToolsButton, false);
  }
}

async function fetchDatabaseStatus() {
  try {
    const response = await fetch("/api/database");
    if (!response.ok) {
      throw new Error("Database status request failed");
    }

    const data = await response.json();
    renderDatabaseStatus(data);
  } catch (error) {
    if (dbStatusText) {
      dbStatusText.textContent = "Database offline";
    }
    if (dbStatusHint) {
      dbStatusHint.textContent = "Unable to reach backend database status.";
    }
  }
}

async function loadHistory() {
  try {
    const response = await fetch("/api/history?limit=6");
    if (!response.ok) {
      throw new Error("History request failed");
    }

    const data = await response.json();
    renderHistory(data.runs || []);
  } catch (error) {
    if (historyList) {
      historyList.innerHTML = `
        <article class="history-item">
          <strong>History unavailable</strong>
          <p>Could not load recent analysis runs from the backend.</p>
        </article>
      `;
    }
  }
}

async function loadEvidence() {
  try {
    const response = await fetch("/api/evidence?limit=6");
    if (!response.ok) {
      throw new Error("Evidence request failed");
    }

    const data = await response.json();
    renderEvidence(data.files || []);
  } catch (error) {
    if (evidenceList) {
      evidenceList.innerHTML = `
        <article class="history-item">
          <strong>Evidence vault unavailable</strong>
          <p>Could not load stored evidence records from the backend.</p>
        </article>
      `;
    }
  }
}

async function loadOutput() {
  if (!outputPanel && !dashboardProgressPanel) {
    return;
  }

  latestDashboardResult = null;
  renderDashboardProgress(null);
  renderToolOutput({});
  if (outputPanel) {
    outputPanel.textContent = "Temporary output is empty. Run a new analysis to display it.";
  }
}

async function runAnalysis() {
  const analysisType = analysisTypeSelect?.value || "general";

  if (!dashboardFileInput || dashboardFileInput.files.length === 0) {
    setStatus("Please select a file to upload for analysis.", true);
    setDashboardRunState("error", "Select evidence before starting analysis.", "analysis");
    return;
  }

  const file = dashboardFileInput.files[0];
  const formData = new FormData();
  formData.append("file", file);
  formData.append("analysis_type", analysisType);
  if (outputEmail?.value?.trim()) {
    formData.append("output_email", outputEmail.value.trim());
  }

  setStatus(`Uploading and analyzing ${file.name}...`);
  setDashboardActionBusy(runAnalysisButton, true);
  clearEmailDeliveryStatus();
  latestDashboardResult = null;
  setDashboardRunState(
    "running",
    `Analyzing ${file.name} with ${getDashboardProfileDetails(analysisType).label}.`,
    "analysis",
  );
  setResultView("raw");
  setLoaderVisibility(true);

  try {
    const response = await fetch("/api/upload", {
      method: "POST",
      body: formData,
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Analysis failed");
    }

    renderSummary(data);
    if (outputPanel) {
      outputPanel.textContent = JSON.stringify(data, null, 2);
    }
    if (data.database) {
      renderDatabaseStatus(data.database);
    }
    await loadHistory();
    await loadEvidence();
    if (data.email_delivery) {
      const isError = data.email_delivery.status === "error";
      setEmailDeliveryStatus(
        `${data.email_delivery.message}${data.email_delivery.recipient_email ? ` (${data.email_delivery.recipient_email})` : ""}`,
        isError,
        data.email_delivery.status || (isError ? "error" : "sent"),
      );
    }
    setStatus(`Analysis completed for ${data.file?.name || file.name}.`);
    setDashboardRunState("success", `Analysis completed for ${data.file?.name || file.name}.`, "analysis");
  } catch (error) {
    setStatus(error.message, true);
    latestDashboardResult = null;
    setDashboardRunState("error", error.message, "analysis");
    if (outputPanel) {
      outputPanel.textContent = `Error: ${error.message}`;
    }
  } finally {
    setLoaderVisibility(false);
    setDashboardActionBusy(runAnalysisButton, false);
  }
}

async function sendLatestOutputsToEmail() {
  const recipientEmail = outputEmail?.value?.trim() || currentAuthState.email || "";
  if (!recipientEmail) {
    setEmailDeliveryStatus("Enter an email address before sending outputs.", true, "error");
    setDashboardRunState("error", "Add an email address before sending outputs.", "delivery");
    return;
  }

  setEmailDeliveryStatus(`Sending latest outputs to ${recipientEmail}...`, false, "running");
  setDashboardActionBusy(sendToEmailButton, true);
  setDashboardRunState("running", `Sending the latest output bundle to ${recipientEmail}.`, "delivery");

  try {
    const response = await fetch("/api/email/send-latest", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        recipient_email: recipientEmail,
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Could not send output email");
    }

    const delivery = data.email_delivery || {};
    const deliveryMessage =
      `${delivery.message || "Output email processed"}${delivery.recipient_email ? ` (${delivery.recipient_email})` : ""}`;
    setEmailDeliveryStatus(
      deliveryMessage,
      delivery.status === "error",
      delivery.status || (delivery.status === "error" ? "error" : "sent"),
    );
    setDashboardRunState(
      delivery.status === "error" ? "error" : "success",
      deliveryMessage,
      "delivery",
    );
  } catch (error) {
    setEmailDeliveryStatus(error.message, true, "error");
    setDashboardRunState("error", error.message, "delivery");
  } finally {
    setDashboardActionBusy(sendToEmailButton, false);
  }
}

async function submitContactForm() {
  const nameInput = document.getElementById("name");
  const emailInput = document.getElementById("email");
  const messageInput = document.getElementById("msg");
  const name = nameInput?.value?.trim();
  const email = emailInput?.value?.trim();
  const message = messageInput?.value?.trim();

  if (!name || !email || !message) {
    if (contactStatus) {
      contactStatus.textContent = "Please fill in your name, email, and message.";
      setMessageState(contactStatus, "error");
    }
    return false;
  }

  try {
    const response = await fetch("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, email, message }),
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Could not save message");
    }

    if (contactStatus) {
      const linkedEmail = data.account_email || data.email || email;
      contactStatus.textContent = `Message saved with ID ${data.message_id} and linked to ${linkedEmail}.`;
      setMessageState(contactStatus, "success");
    }

    if (nameInput) {
      nameInput.value = "";
    }
    if (emailInput) {
      emailInput.value = currentAuthState.email || "";
    }
    if (messageInput) {
      messageInput.value = "";
    }

    await fetchDatabaseStatus();
  } catch (error) {
    if (contactStatus) {
      contactStatus.textContent = error.message;
      setMessageState(contactStatus, "error");
    }
  }

  return false;
}

function validateForm() {
  void submitContactForm();
  return false;
}

window.addEventListener("DOMContentLoaded", () => {
  initializeResponsiveNavigation();
  refreshToolsButton?.addEventListener("click", fetchTools);
  runAnalysisButton?.addEventListener("click", runAnalysis);
  sendToEmailButton?.addEventListener("click", sendLatestOutputsToEmail);
  workbenchFileTrigger?.addEventListener("click", () => {
    toolFileInput?.click();
  });
  toolFileInput?.addEventListener("change", () => {
    updateWorkbenchFilePickerState();
    setWorkbenchFormatsExpanded(false);
  });
  workbenchFormatToggle?.addEventListener("click", () => {
    const isExpanded = workbenchFormatToggle.getAttribute("aria-expanded") === "true";
    setWorkbenchFormatsExpanded(!isExpanded);
  });
  workbenchLaunchButton?.addEventListener("click", () => {
    void launchWorkbenchDirect(false);
  });
  workbenchPrimaryButton?.addEventListener("click", runWorkbenchPrimary);
  workbenchSecondaryButton?.addEventListener("click", runWorkbenchSecondary);
  workbenchWorkspaceButton?.addEventListener("click", runWorkbenchWorkspace);
  workbenchDisplayOutputButton?.addEventListener("click", displayWorkbenchOutput);
  workbenchSaveOutputButton?.addEventListener("click", saveWorkbenchOutput);
  workbenchRefreshOutputButton?.addEventListener("click", refreshWorkbenchOutput);
  loginForm?.addEventListener("submit", submitLoginForm);
  registerForm?.addEventListener("submit", submitRegisterForm);
  ownerResetForm?.addEventListener("submit", submitOwnerResetForm);

  bindDashboardInteractions();
  syncSharedChrome();
  void loadAuthState();

  if (toolCards || dashboardToolList) {
    void fetchTools();
  }
  if (dbStatusText || dbStatusHint) {
    void fetchDatabaseStatus();
  }
  if (historyList) {
    void loadHistory();
  }
  if (evidenceList) {
    void loadEvidence();
  }
  if (outputPanel || dashboardProgressPanel) {
    void loadOutput();
  }
  if (labsGrid) {
    bindLabInteractions();
    void loadToolLabs();
  }
  if (workbenchRoot) {
    void loadWorkbench();
  }
});
