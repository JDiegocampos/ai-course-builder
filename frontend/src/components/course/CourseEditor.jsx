/**
 * Course Editor Component.
 *
 * Allows editing the basic information of a course.
 */

import { useEffect, useState } from "react";

import {
    Alert,
    Box,
    Button,
    Paper,
    TextField,
    Typography,
} from "@mui/material";

import { updateCourse } from "../../api/courseApi";

export default function CourseEditor({
    course,
    onUpdated,

}) {

    const [title, setTitle] = useState("");
    const [description, setDescription] = useState("");
    const [saving, setSaving] = useState(false);
    const [success, setSuccess] = useState(false);

    useEffect(() => {

        if (!course) return;
        setTitle(course.title);
        setDescription(course.description);

    }, [course]);

    async function handleSave() {
        setSaving(true);
        setSuccess(false);

        try {

            const response = await updateCourse(
                course.id,

                {
                    title,
                    description,
                }
            );

            onUpdated(response.data.data);
            setSuccess(true);
        }

        finally {
            setSaving(false);
        }

    }

    return (

        <Paper
            sx={{
                mt: 3,
                p: 3,
            }}

        >

            <Typography
                variant="h6"
                gutterBottom
            >
                Course Information
            </Typography>

            {
                success && (

                    <Alert

                        severity="success"

                        sx={{
                            mb:2,
                        }}
                    >
                        Course updated successfully.
                    </Alert>
                )
            }

            <TextField

                fullWidth
                label="Title"
                value={title}
                onChange={(e)=>setTitle(e.target.value)}
                
                sx={{
                    mb:2,
                }}
            />

            <TextField
                fullWidth
                multiline
                minRows={4}
                label="Description"
                value={description}
                onChange={(e)=>setDescription(e.target.value)}
            />

            <Box
                sx={{
                    mt:3,
                }}

            >

                <Button
                    variant="contained"
                    onClick={handleSave}
                    disabled={saving}
                >
                    Save Changes
                </Button>
            </Box>
        </Paper>
    );
}