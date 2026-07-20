/**
 * Global application layout.
 */

import {
    AppBar,
    Box,
    Container,
    Toolbar,
    Typography,
} from "@mui/material";

export default function Layout({ children }) {

    return (

        <>
            <AppBar position="static">

                <Toolbar>

                    <Typography
                        variant="h6"
                    >
                        AI Course Builder
                    </Typography>
                </Toolbar>
            </AppBar>

            <Container
                maxWidth="lg"
                sx={{
                    mt:4,
                    mb:5,
                }}
            >
                {children}
            </Container>

            <Box
                sx={{
                    mt:8,
                    mb:3,
                    textAlign:"center",
                    color:"gray",
                }}
            >
                AI Course Builder · Technical Assessment
            </Box>
        </>
    );
}