/**
 * Home Page.
 *
 * Landing page where the user starts the generation
 * process by describing the desired course.
 */

import { useState } from "react";
import { useNavigate } from "react-router-dom";

import {
    Box,
    Button,
    Paper,
    TextField,
    Typography,
} from "@mui/material";

import ErrorAlert from "../components/common/ErrorAlert";
import Loading  from "../components/common/Loading";
import Layout from "../components/common/Layout";
import { createDraft } from "../api/courseApi";

export default function Home() {
    const navigate = useNavigate();
    const [instruction, setInstruction] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");
    const handleGenerate = async () => {

        if (!instruction.trim()) {
            setError("Please describe the course.");
            return;
        }

        try {
            setLoading(true);
            setError("");

            const response = await createDraft(
                instruction
            );
            const course = response.data.data;

            navigate(`/course/${course.id}`);

        } catch (error) {
            console.error(error);
            setError(
                "Unexpected error generating the course."
            );

        } finally {
            setLoading(false);
        }
    };

    return (

        <Layout maxWidth="md">

            <Box
                sx={{
                    mt: 10,
                }}
            >

                <Paper
                    elevation={3}
                    sx={{
                        p: 5,
                    }}
                >

                    <Typography
                        variant="h4"
                        gutterBottom
                    >
                        AI Course Builder
                    </Typography>

                    <Typography
                        color="text.secondary"
                        sx={{
                            mb: 4,
                        }}
                    >
                        Describe the course you want to create.
                    </Typography>

                    {
                        error && (
                            <ErrorAlert
                                severity="error"
                                sx={{
                                    mb: 2,
                                }}
                            >
                                {error}
                            </ErrorAlert>
                        )
                    }

                    <TextField
                        fullWidth
                        multiline
                        minRows={8}
                        label="Course description"
                        value={instruction}
                        onChange={(e) =>
                            setInstruction(
                                e.target.value
                            )
                        }
                    />

                    <Button
                        sx={{
                            mt: 3,
                        }}
                        variant="contained"
                        size="large"
                        onClick={handleGenerate}
                        disabled={loading}
                    >

                        {
                            loading
                                ? <Loading
                                    size={25}
                                    color="inherit"
                                />
                                : "Generate Course"
                        }
                    </Button>
                </Paper>
            </Box>
        </Layout>
    );
}