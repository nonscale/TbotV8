import { Outlet } from 'react-router-dom';
import NavigationBar from './NavigationBar';

const Layout = () => {
  const layoutStyle: React.CSSProperties = {
    display: 'flex',
    flexDirection: 'column',
    height: '100vh',
  };

  const contentStyle: React.CSSProperties = {
    flex: 1,
    padding: '1rem',
    overflowY: 'auto', // Add scroll for content overflow
  };

  return (
    <div style={layoutStyle}>
      <NavigationBar />
      <main style={contentStyle}>
        <Outlet />
      </main>
    </div>
  );
};

export default Layout;
