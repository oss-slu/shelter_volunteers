import { useState } from "react";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import { faSignOutAlt, faUserCircle, faHouse } from "@fortawesome/free-solid-svg-icons";
import { useSidebar } from "../contexts/DashboardContext";
import { useNavigate, useLocation } from "react-router-dom";
import { useCurrentDashboard } from "../contexts/DashboardContext";
import { SidebarButton } from "./SidebarButton";
import { DashboardSelector } from "./DashboardSelector";
export const Header = ({ user }) => {
  const [userMenuOpen, setUserMenuOpen] = useState(false);
  const { isSidebarOpen } = useSidebar();
  const navigate = useNavigate();
  const location = useLocation();
  const { currentDashboard } = useCurrentDashboard();
  const name = user?.name || "Volunteer";

  // Determine the base path for the current dashboard type (e.g., /volunteer-dashboard)
  const dashboardBasePath = currentDashboard
    ? `/${currentDashboard.type}-dashboard${currentDashboard.type === "shelter" ? `/${currentDashboard.id}` : ""}`
    : "";

  const handleProfileClick = () => {
    const onVolunteerRoutes =
      location.pathname.startsWith("/volunteer-dashboard") ||
      currentDashboard?.type === "volunteer";
    if (onVolunteerRoutes) {
      navigate("/volunteer-dashboard/profile");
    } else {
      navigate(dashboardBasePath || "/");
    }
    setUserMenuOpen(false);
  };

  return (
    <header className="header">
      <div style={{ display: "flex", alignItems: "center", gap: "1rem" }}>
        {!isSidebarOpen && <SidebarButton />}
        <span className="header-brand">
          <span className="header-brand-mark" aria-hidden="true">
            VC
          </span>{" "}
          Volunteer Connect
        </span>
        {currentDashboard && !isSidebarOpen && <DashboardSelector />}
      </div>
      <div style={{ position: "relative" }}>
        <button
          type="button"
          onClick={() => setUserMenuOpen(!userMenuOpen)}
          className="dropdown-menu-button"
          aria-expanded={userMenuOpen}
          aria-label="Open account menu">
          {user?.picture ? (
            <img src={user.picture} alt="" className="user-avatar" />
          ) : (
            <span className="user-avatar user-avatar--fallback" aria-hidden="true">
              {name.charAt(0).toUpperCase()}
            </span>
          )}
          <span className="dropdown-name">{name}</span>
        </button>
        {userMenuOpen && (
          <div className="dropdown-menu-item">
            <div className="sidebar-header">{user?.email}</div>
            <button type="button" onClick={handleProfileClick} className="dropdown-item">
              <FontAwesomeIcon icon={faUserCircle} />
              View Profile
            </button>
            <button
              type="button"
              onClick={() => {
                navigate("/");
                setUserMenuOpen(false);
              }}
              className="dropdown-item">
              <FontAwesomeIcon icon={faHouse} />
              All Dashboards
            </button>
            {/* Existing Logout Button */}
            <button
              type="button"
              onClick={() => {
                setUserMenuOpen(false);
                navigate("/logout");
              }}
              className="dropdown-item">
              <FontAwesomeIcon icon={faSignOutAlt} />
              Logout
            </button>
          </div>
        )}
      </div>
    </header>
  );
};
