import React from 'react';

const Footer = () => {
  return (
    <footer className="bg-dark-800/80 backdrop-blur-lg border-t border-dark-700 px-6 py-3">
      <div className="flex justify-between items-center text-xs text-gray-500">
        <p>© 2024 AI Memory OS. All rights reserved.</p>
        <div className="flex items-center gap-4">
          <span className="flex items-center gap-1">
            <span className="w-1.5 h-1.5 bg-green-500 rounded-full animate-pulse"></span>
            System Online
          </span>
          <a href="#" className="hover:text-gray-300 transition-colors">Privacy</a>
          <a href="#" className="hover:text-gray-300 transition-colors">Terms</a>
        </div>
      </div>
    </footer>
  );
};

export default Footer;