import React from 'react';

const StrategyBuilderPage = () => {
  // --- Styles ---
  const pageStyle: React.CSSProperties = {
    display: 'flex',
    flexDirection: 'column',
    height: '100%',
  };

  const toolbarStyle: React.CSSProperties = {
    display: 'flex',
    flexWrap: 'wrap', // Allow items to wrap to the next line
    alignItems: 'center',
    padding: '10px',
    borderBottom: '2px solid #ccc',
    backgroundColor: '#f7f7f7',
    gap: '20px', // Add space between sections
  };

  const sectionStyle: React.CSSProperties = {
    display: 'flex',
    alignItems: 'center',
    gap: '8px', // Add space between items in a section
  };

  const sectionTitleStyle: React.CSSProperties = {
    fontWeight: 'bold',
    marginRight: '10px',
  };

  const buttonStyle: React.CSSProperties = {
    padding: '5px 10px',
    border: '1px solid #ccc',
    borderRadius: '4px',
    cursor: 'pointer',
    backgroundColor: 'white',
  };

  const inputStyle: React.CSSProperties = {
    padding: '5px',
    border: '1px solid #ccc',
    borderRadius: '4px',
  };

  // --- Component ---
  return (
    <div style={pageStyle}>
      <h1>Strategy Builder</h1>
      <div style={toolbarStyle}>
        {/* 1차/2차 스캔 버튼 */}
        <div style={sectionStyle}>
          <button style={buttonStyle}>1차 스캔</button>
          <button style={buttonStyle}>2차 스캔</button>
        </div>

        {/* 지표 (Indicators) */}
        <div style={sectionStyle}>
          <span style={sectionTitleStyle}>지표:</span>
          <button style={buttonStyle}>이동평균선 ▼</button>
        </div>

        {/* 기본데이터 (Basic Data) */}
        <div style={sectionStyle}>
          <span style={sectionTitleStyle}>기본데이터:</span>
          <button style={buttonStyle}>open</button>
          <button style={buttonStyle}>high</button>
          <button style={buttonStyle}>low</button>
          <button style={buttonStyle}>close</button>
          <button style={buttonStyle}>volume</button>
          <button style={buttonStyle}>amount</button>
        </div>

        {/* 연산자 (Operators) */}
        <div style={sectionStyle}>
          <span style={sectionTitleStyle}>연산자:</span>
          <button style={buttonStyle}>+</button>
          <button style={buttonStyle}>-</button>
          <button style={buttonStyle}>*</button>
          <button style={buttonStyle}>/</button>
          <button style={buttonStyle}>&gt;</button>
          <button style={buttonStyle}>&lt;</button>
          <button style={buttonStyle}>AND</button>
          <button style={buttonStyle}>OR</button>
        </div>

        {/* 숫자 (Numbers) */}
        <div style={sectionStyle}>
          <span style={sectionTitleStyle}>숫자:</span>
          <input type="number" style={inputStyle} placeholder="Enter number..." />
        </div>
      </div>
      {/* 캔버스 및 결과 영역은 여기에 추가될 예정입니다. */}
    </div>
  );
};

export default StrategyBuilderPage;
