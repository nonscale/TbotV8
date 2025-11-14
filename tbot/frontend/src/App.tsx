import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';
import StrategyManagementPage from './pages/StrategyManagementPage';
import DashboardPage from './pages/DashboardPage';
import AnalysisPage from './pages/AnalysisPage';
import StrategyBuilderPage from './pages/StrategyBuilderPage';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<DashboardPage />} /> {/* 기본 페이지를 대시보드로 설정 */}
          <Route path="strategy-management" element={<StrategyManagementPage />} />
          <Route path="dashboard" element={<DashboardPage />} />
          <Route path="analysis" element={<AnalysisPage />} />
          <Route path="strategy-builder" element={<StrategyBuilderPage />} />
        </Route>
      </Routes>
    </Router>
  );
}

export default App;
