import { BrowserRouter, Routes, Route } from "react-router-dom";

import Home from "../pages/Home";
import Editor from "../pages/Editor";

export default function AppRoutes() {
    return (
        <BrowserRouter>
            <Routes>
                <Route path="/" element={<Home />} />
                <Route path="/course/:id" element={<Editor />} />
            </Routes>
        </BrowserRouter>
    );
}